"""Month 3 pipeline: from raw data to an analysis-ready ward dataset.

Run from the root of your repository:
    uv run month-03/week-14/my_pipeline.py
"""
import logging
import time
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

import my_wards_tools as mwt

# _______________ settings: the only part you edit for your own project _________________
WARDS = Path("data/processed/shomolu_wards.gpkg")
WARDS_LAYER = "wards"
SCHOOLS = Path("data/processed/shomolu_primary_schools.gpkg")
SCHOOLS_LAYER = "schools"
POPULATION_AGE_5_9_MALE = Path("data/raw/agesex_m5.tif")
POPULATION_AGE_5_9_FEMALE = Path("data/raw/agesex_f5.tif")
WORKING_CRS = "EPSG:32631"
REACH_M = 500
OUT_DIR = Path("month-03/week-14/outputs")
#-----------------------------------------------------------------------------------------

OUT_DIR.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
  level=logging.INFO,
  format="%(asctime)s %(levelname)s %(message)s",
  handlers=[
    logging.FileHandler(OUT_DIR / "my_pipeline.log", mode="w"),
    logging.StreamHandler()
  ]
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)
log = logging.getLogger("my_pipeline")

def load():
  """Read every input and report how many rows each one has."""
  wards = mwt.load_layer(WARDS, WARDS_LAYER)
  schools = mwt.load_layer(SCHOOLS, SCHOOLS_LAYER)
  log.info("Loaded %d wards, %d schools rows", len(wards), len(schools))
  return wards, schools

def prepare(wards, schools):
  """Put both vector layers in the working CRS with valid geometry."""
  wards = mwt.prepare(wards, WORKING_CRS)
  schools = mwt.prepare(schools, WORKING_CRS)
  log.info("Reprojected everything to %s", WORKING_CRS)
  return wards, schools

def analyse(wards, schools):
  """Add one indicator column at a time to the wards layer showing the area of ward and unreached area and the percentage of population within 500m of school."""
  wards["area_km2"] = (wards.area / 1_000_000).round(2)
  wards, unreached = mwt.area_beyond(wards, schools, REACH_M, "area_beyond_500m_km2")
  wards = mwt.add_raster(wards, POPULATION_AGE_5_9_MALE, POPULATION_AGE_5_9_FEMALE, "sum_pop")
  wards = mwt.add_raster(wards, POPULATION_AGE_5_9_MALE, POPULATION_AGE_5_9_FEMALE, "pop_beyond_500m", shapes=unreached)
  wards = mwt.pct_within(wards, "sum_pop", "pop_beyond_500m", "pop_pct_within_500m")
  log.info("Analysis complete")

  return wards

def check(wards):
  """Test results against things that must be true, and warn if not."""
  matched_area_beyond = (wards["area_beyond_500m_km2"] > 0).sum()
  matched_pop_beyond = (wards["pop_beyond_500m"].notna() > 0).sum()

  if (matched_pop_beyond != matched_area_beyond):
    log.warning("Population not recorded for some unreached areas")
  else:
    log.info("checked passed: population is recorded for all unreached areas")

  pct = wards["pop_pct_within_500m"]
  if ((pct < 0) | (pct > 100)).any():
    log.warning("Some percentages are outside 0 to 100")
  else:
    log.info("Checked passed: every percentage is between 0 and 100")

def export(wards, schools):
  """Write the dataset, a table and a map into the outputs folder."""

  cols = ["wardname", "lganame", "statename", "area_km2", "area_beyond_500m_km2", "sum_pop", "pop_beyond_500m", "pop_pct_within_500m"]
  gpkg_gdf = wards[cols + ["geometry"]]
  gpkg_gdf.to_file(OUT_DIR / "shomolu_ward_indicators.gpkg", layer="ward_indicators")
  table = wards[cols]
  table.to_csv(OUT_DIR / "shomolu_ward_indicators.csv", index=False)

  fig, ax = plt.subplots(figsize=(7,8))
  wards.plot(ax=ax, column="pop_pct_within_500m", cmap="YlOrRd", legend=True, edgecolor="#037EBE", legend_kwds={"label": "% of population age 5 to 9 within 500m"})
  schools.plot(ax=ax, color="#0B1F33", markersize=10)
  ax.set_title("Schools reach by ward for Children within Age 5 to 9")
  ax.set_axis_off()
  fig.savefig(OUT_DIR / "school_reach.map.png", dpi=150, bbox_inches="tight")
  log.info("Wrote outputs to %s", OUT_DIR)

def main():
  start = time.perf_counter()
  wards, schools = load()
  wards, schools = prepare(wards, schools)
  wards = analyse(wards, schools)
  check(wards)
  export(wards, schools)
  log.info("Pipeline finished in %.1f seconds", time.perf_counter() - start)

if __name__ == "__main__":
  main()