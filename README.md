# My GeoDev Lab Africa project

What percentage of primary school-aged children in each ward of Shomolu Local Government Area, Lagos State, live within 500 meters of a primary school?

Built over twelve months with GeoDev Lab Africa, Cohort One.
See project-brief.md for the full brief.

## Month 2: development environment and early python

- Week 5: set up Python, VS Code and the terminal. hello.py runs
- Week 6: set up the project with uv and added pandas. check.py prints the pandas version
- Week 7: analyse.py reads wards.csv, converts each area and classifies each ward
- Week 8: inspect_data.py summarizes population in my Shomolu wards data.
- Week 9: summary.py used dictionary and functions for consolidation and refactoring

### Month 2 reflection

I was able to read a csv file using python, ensure it is clean and then use it to summarize data. Dictionary and using functions properly especially for refactoring clicked. With practice, I'm sure I will understand more and more. The capstone for the month was able to summarize certain metrics in my data such as the count, minimum, maximum and average.

## Month 3: geospatial Python and automation heading

- Week 10: Geopandas, Loaded, checked, joined and mapped practical data and my ward and school layer in code.
- Week 11: CRS and spatial operations. Reprojected to EPSG:36231 and measured area.
- Week 12: Rasters. Computed NDVI for Shomolu and summarized it per ward.
- Week 13: Batch processing. my_batch.py clips every file in a folder to my study area and logs each run.
- Week 14: Pipeline. One command builds ward areas, area beyond 500m reach from schools and percentage within 500m for wards.

### Month 3 reflection

I was able to read a geopackage layer using geopandas and reprojected the coordinate. I was also able to read rasters using rasterio. The capstone for the month was able answer my reseach question and generate outputs using pipeline developed to automate tasks. This workflow is then run using one line of code.
