# Week 14: Analysis Pipeline

## What this folder contains

- wards_tools.py: Reusable functions for the Month 3 pipeline (Reference build)
- pipeline.py: moves from raw data to an analysis-ready ward dataset (Reference build)
- my_wards_tools.py: The script for all resuable functions required for my pipeline.
- my_pipeline.py: main pipeline showing workflow in answering research question. It will load layers, prepare the layers, analyze the data, perform checks and then export outputs.

## How to run it

From the repository root:

- uv run month-03/week-14/pipeline.py
- uv run month-03/week-14/my_pipeline.py

## What I found

- After running the script, out of 16 wards, only 3 wards did not have complete coverage according to the result.

## Limitation of method

- When calculating the area of unreached polygon within each ward, it recorded 5 wards however when I calculated percentage of population within reach, it only gave me 3 wards without complete coverage.
