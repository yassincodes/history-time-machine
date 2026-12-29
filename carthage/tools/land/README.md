How the ground was made. Run in an empty folder, in this order (needs numpy, pillow, scipy, shapely, pyarrow):

1. `mkdir dem ov; python3 dem.py dem` heights: Terrain Tiles on AWS (zoom 14).
2. `python3 ov.py base water ov/water.json` today's shore and lagoons: Overture Maps 2026-12-16.0, from OpenStreetMap (ODbL). `base land` and `base infrastructure` give the outlines of the ruins.
3. `python3 coast.py; python3 land.py <repository>/` writes `site/cities/carthage.dem` and `carthage/data/land.json`.
4. `python3 ov.py buildings building ov/building.json; python3 ov.py transportation segment ov/segment.json; python3 -I today.py ov <repository>/carthage/data/today.json` houses, streets and railway of today.
