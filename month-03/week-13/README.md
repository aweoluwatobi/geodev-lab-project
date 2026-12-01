# Week 13: Batch Processing

## What this folder contains

- paths_demo.py: find the csv files used for the guided practicals.
- batch_convert.py: The script converts every facility CSV in a folder into a Geopackage of points.
- my_batch.py: The script clips every layer in Geopackage format in a folder to study area and generate a new Geopackage for each layer.

## How to run it

From the repository root:

- uv run month-03/week-13/paths_demo.py
- uv run month-03/week-13/batch_convert.py
- uv run month-03/week-13/my_batch.py

## What I found
- After running the file, one of them reportely failed. According to the log file, it reported this: ERROR Failed on Lagos_pry_school.gpkg: CRS mismatch: Lagos_pry_school.gpkg is EPSG:4326, expected EPSG:32631. This means that the CRS of the layer to be clipped was not in the same coordinate system with the study area boundary hence the error.
- To handle this issue, we decided to standardize things by first reprojecting any input layer to the working CRS if it has a different coordinate system so the clip operation is succesfully carried out.

