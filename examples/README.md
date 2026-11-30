# kharita gallery

Each notebook runs top to bottom on open data. Run them from this folder; downloads are saved in `data/raw/` and reused.

| Notebook | Shows | Data | Licence |
| --- | --- | --- | --- |
| [01 Sudan by state](01_sudan_states.ipynb) | Print-style choropleth, dark 3D, proportional circles, classifications side by side | 2008 census (U.S. Census Bureau via HDX), state names from geoBoundaries | CC BY 4.0; CC BY 3.0 IGO |
| [02 Central Khartoum](02_khartoum_city.ipynb) | Roads by class and rank, street names, 3D buildings at true height, streets over imagery | Overture Maps | ODbL and others |
| [03 Earthquakes](03_earthquakes.ipynb) | Circles by strength, colour by depth, labels, glow | USGS earthquake feed | Public domain |
| [04 Food insecurity](04_food_security.ipynb) | IPC phases with their official colours, share in crisis | IPC via HDX (manual download), geoBoundaries | See HDX; CC BY 3.0 IGO |
| [05 US unemployment](05_us_unemployment.ipynb) | County choropleth, diverging around the national rate, quantiles against fixed breaks | BLS and Census via plotly/datasets | Public domain |
| [06 Power plants](06_power_plants.ipynb) | 35,000 points with fixed fuel colours, sized by capacity; Sudan on imagery | Global Power Plant Database (WRI) | CC BY 4.0 |
| [07 Jebel Marra in relief](07_terrain.ipynb) | Contours as a topographic map, over imagery, by detail level, coloured over relief | Mapzen Terrain Tiles; Sentinel-2 cloudless (EOX) | Open; CC BY-SA 4.0 |

Notebooks 01 and 02 use the files made by `notebooks/00_sudan_data.ipynb` and `notebooks/00b_city_data.ipynb`. Notebook 07 needs `pip install kharita[terrain]`.

Basemaps: OpenFreeMap, OpenMapTiles, OpenStreetMap contributors; imagery and elevation as credited on each map.
