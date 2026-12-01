"""Clip every layer in Geopackage format in a folder to study area and generate a new Geopackage for each layer.
Run from the root of your repository:
    uv run month-03/week-13/my_batch.py
"""
import logging
import time
from pathlib import Path

import geopandas as gpd
import pandas as pd

INPUT_FOLDER = Path("data/raw/week13_data")
OUTPUT_FOLDER = Path("data/processed/clipped_layers")
SUMMARY_FILE = Path("month-03/week-13/my_batch_summary.csv")
LOG_FILE = Path("month-03/week-13/my_batch_run.log")
OVERWRITE = False
BOUNDARY_FILE = INPUT_FOLDER / "Shomolu_lga.gpkg"
CLIPPED_BOUNDARY = gpd.read_file(BOUNDARY_FILE)
WORKING_CRS = CLIPPED_BOUNDARY.crs

logging.basicConfig(
  level=logging.INFO,
  format="%(asctime)s %(levelname)s %(message)s",
  handlers=[logging.FileHandler(LOG_FILE), logging.StreamHandler()]
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)

def clip_to_boundary(gpkg_path):
  gdf = gpd.read_file(gpkg_path)

  CRS_mismatch = gdf.crs != WORKING_CRS
  if CRS_mismatch:
    raise ValueError(f"CRS mismatch: {gpkg_path.name} is {gdf.crs}, expected {WORKING_CRS}")
  clipped = gpd.clip(gdf, CLIPPED_BOUNDARY)
  return clipped

    # clipped = clipped.to_crs(WORKING_CRS)
    # layers.to_crs(epsg=WORKING_CRS, inplace=True)

def process_one(gpkg_path):
  out_path = OUTPUT_FOLDER / f"{gpkg_path.stem}_clipped.gpkg"
  if out_path.exists() and not OVERWRITE:
    logging.info("Skipping %s, output already exists", gpkg_path.name)
    return {"file": gpkg_path.name, "status": "skipped"}
  clipped_layers = clip_to_boundary(gpkg_path)
  clipped_layers.to_file(out_path, layer=gpkg_path.stem)

  logging.info("Clipped %s", gpkg_path.name)
  return {"file": gpkg_path.name, "status": "done"}

def main():
  start = time.perf_counter()
  OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
  results = []
  for gpkg_path in sorted(INPUT_FOLDER.glob("*.gpkg")):
    if gpkg_path == BOUNDARY_FILE:
      continue
    try:
      results.append(process_one(gpkg_path))
    except Exception as error:
      logging.error("Failed on %s: %s", gpkg_path.name, error)
      results.append(
        {"file": gpkg_path.name, "status": "failed"}
      )
  summary = pd.DataFrame(results)
  summary.to_csv(SUMMARY_FILE, index=False)
  elapsed = time.perf_counter() - start
  logging.info("Finished %d files in %.1f seconds", len(results), elapsed)
  print(summary)

if __name__ == "__main__":
  main()
