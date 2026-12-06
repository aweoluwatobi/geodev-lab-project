"""Reusable function for the Month 3 pipeline."""
import geopandas as gpd
import numpy as np
import pandas as pd
import rasterio
from rasterio.io import MemoryFile
from rasterio.mask import mask


def load_layer(path, layer=None):
  """Read a vector layer, refusing one that is empty or has no CRS."""
  data = gpd.read_file(path, layer=layer)
  if data.empty:
    raise ValueError(f"{path} has no features")
  if data.crs is None:
    raise ValueError(f"{path} has no CRS; set it before running")
  return data

def prepare(layer, crs):
  """Reproject a layer and repair any invalid geometry"""
  layer = layer.to_crs(crs)
  layer["geometry"] = layer.make_valid()
  return layer

def area_beyond(polygons, points, distance_m, out_col):
  """Find area of each polygon within and farther than distance_m from any point."""
  reach = points[["geometry"]].copy()
  reach["geometry"] = reach.buffer(distance_m)
  reach = reach.dissolve()
  unreached = polygons.geometry.difference(reach.geometry.iloc[0])

  polygons[out_col] = unreached.area / 1_000_000
  return polygons, unreached

# USE RASTER CALCULATOR TO ADD BOTH RASTERS TO RETURN NEW RASTER

def add_raster(polygons, raster_path_a, raster_path_b, out_col, shapes=None):
  """Add rasters together before finding the total cell value inside each polygon"""
  with (
    rasterio.open(raster_path_a) as src_a, 
    rasterio.open(raster_path_b) as src_b
  ):
    arr_a = src_a.read(1).astype("float64")
    arr_b = src_b.read(1).astype("float64")

    if src_a.nodata is not None:
      arr_a = np.where(
        np.isclose(arr_a, src_a.nodata) | (arr_a < 0), 0.0, arr_a
      )
    else:
      arr_a = np.where(arr_a < 0, 0.0, arr_a)

    if src_b.nodata is not None:
      arr_b = np.where(
        np.isclose(arr_b, src_b.nodata) | (arr_b < 0), 0.0, arr_b
      )
    else:
      arr_b = np.where(arr_b < 0, 0.0, arr_b)

    total = arr_a + arr_b

    profile = src_a.profile.copy()
    for key in ("blockxsize", "blockysize", "tiled"):
      profile.pop(key, None)

    profile.update(
      driver="GTiff",
      height=total.shape[0],
      width=total.shape[1],
      count=1,
      dtype="float64",
      transform=src_a.transform,
      crs=src_a.crs,
      nodata=src_a.nodata
    )
    target_geoms = polygons.geometry if shapes is None else shapes
    target_gdf = polygons[["geometry"]].copy()
    target_gdf["geometry"] = target_geoms
    matched_shapes = target_gdf.to_crs(profile["crs"]).geometry

    sums = []
    with MemoryFile() as memfile:
      with memfile.open(**profile) as dataset:
        dataset.write(total, 1)

        for geom in matched_shapes:
          if geom is None or geom.is_empty:
            sums.append(0.0)
            continue
          try:
            cells, _ = mask(dataset, [geom], crop=True, filled=False)
            valid = cells.compressed()
            valid = valid[(valid != -9999.0) & (valid >=0)]
            sums.append(float(valid.sum()) if valid.size > 0 else 0.0)
          except ValueError:
            sums.append(0.0)
  polygons[out_col] = sums
  return polygons

def pct_within(polygons, total_col, beyond_col, out_col, decimals=2):
  """Find percentage within reach after subtracting beyond_col from total_col"""
  total = polygons[total_col].astype("float64")
  beyond = polygons[beyond_col].astype("float64")

  within = total - beyond
  polygons[out_col] = round((within / total) * 100, decimals)
  return polygons