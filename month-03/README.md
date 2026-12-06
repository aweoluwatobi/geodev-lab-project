# Month 3: Geospatial Python and automation

## The question

What is the percentage of children between age 5 to 9 living within 500m from a school?

## What the pipeline does

- Load - Read every input and report how many rows each one has.
- Prepare - Put both vector layers in the working CRS with valid geometry.
- Analyze - Add one indicator column at a time to the wards layer showing the area of ward and unreached area and the percentage of population within 500m of school.
- Check - Test results against things that must be true, and warn if not.
- Export - "Write the dataset, a table and a map into the outputs folder.

## How to run it

1. Clone the repository and run `uv sync` to install the environment.
2. Put the input files in place (see data-notes.md for sources).
3. From the repository root: `uv run month-03/week-14/my_pipeline.py`

## Inputs

| File                                                   | Source | Notes                                              |
| ------------------------------------------------------ | ------ | -------------------------------------------------- |
| Wards                                                  | Grid3  | Wards already exported to cover only Shomolu LGA   |
| Schools                                                | Grid3  | Schools already exported to cover only Shomolu LGA |
| Modelled gridded population estimates for Nigeria v3.0 | Grid3  | Use of two raster for male and female age 5 - 9    |

## Outputs

| File                         | What it holds                                                             |
| ---------------------------- | ------------------------------------------------------------------------- |
| my_pipeline.log              | keeps log of all info, warnings and errors                                |
| shomolu_ward_indicators.csv  | csv file showing all relevant indicators to answer question               |
| shomolu_ward_indicators.gpkg | wards geopackage file showing relevant indicators in attribute table      |
| school_reach_map.png         | output map showing the percentage of population within reach in each ward |

## Findings

- Out of 16 wards, only 3 wards did not have complete coverage according to the result output.

## Limitations

- When calculating the area of unreached polygon within each ward, it recorded 5 wards however when I calculated percentage of population within reach, it only gave me 3 wards without complete coverage.

## Weekly work

- [Week 10](week-10/) Geopandas
- [Week 11](week-11/) CRS and spatial operations
- [Week 12](week-12/) Rasters
- [Week 13](week-13/) Batch processing
- [Week 14](week-14/) Pipeline
