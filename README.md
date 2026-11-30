# kharita

Classified, legended, good-looking [Lonboard](https://github.com/developmentseed/lonboard) maps from one style string, the way Tailwind styles a web page.

```python
import geopandas as gpd
import kharita as kh

states = gpd.read_file("data/processed/sudan_states.gpkg")
kh.map(states, "theme-paper fill-[pop/area_km2] ramp-ylorrd scheme-q5 stroke-white",
       legend={"title": "People per km2"}, title="Population density")
```

That one call classifies the data into five quantile classes, colours them, draws a legend with class counts, puts a title card on the map and picks a print-style basemap with the place names above your data. *Kharita* is Arabic for map.

## Install

kharita is not on PyPI yet. Until the 0.1.0 release, install it from GitHub:

```bash
pip install "kharita @ git+https://github.com/MuniebA/kharita"
# with contour lines from elevation tiles:
pip install "kharita[terrain] @ git+https://github.com/MuniebA/kharita"
```

Python 3.11 or newer. Maps show in Jupyter, JupyterLab and VS Code notebooks, and export to a single HTML file with `.to_html("map.html")`.

## What a style can say

| You want | You write |
| --- | --- |
| Colour by a column, classed | `fill-[pop] ramp-viridis scheme-q5` |
| A ratio, smooth colour, no classes | `fill-[pop/area] scheme-linear` |
| Categories with fixed colours | `fill-[fuel]` plus `colors={"Coal": "zinc-400"}` |
| Circles sized by data | `size-[capacity_mw] size-max-16` |
| Lines sized and dashed | `width-[rank] width-max-5 dash-4-2` |
| Your own labels, never overlapping | `label-[name]` |
| 3D | `extrude-[height_m]` |
| A designed basemap | `theme-midnight`, `basemap-paper relief-tint`, `basemap-hybrid`, `theme-poster` |
| Title and legend anywhere, styled | `title_style="top-center bg-white/80 font-serif text-3xl"` |
| Spotlight a site, round poster | `mask-white/80`, `shape="circle"` |
| Recolour the basemap itself | `water-sky-200 roads-none land-[#f5f5f4]` |
| Hover | `tooltip-[name,pop]` |

About 160 named colour ramps (ColorBrewer, matplotlib, Crameri, cmocean, CARTOColors, IPC, ESA WorldCover), every Tailwind colour, keyless basemaps from OpenFreeMap, shaded relief, Sentinel-2 satellite imagery, contour lines with `kh.contours()`, and linked side-by-side maps with `kh.compare()`.

- [Documentation](https://munieba.github.io/kharita/): the full guide, in the style of the Tailwind docs (build it locally with `mkdocs serve`)
- [Cheat sheet](docs/CHEATSHEET.md): every utility on one page
- [Style grammar](docs/GRAMMAR.md): the full rules
- [Gallery](examples/README.md): seven notebooks on open data, from earthquakes to Jebel Marra in relief
- `kh.help()`, `kh.explain(style)`, `kh.ramps()` and `kh.colors()` in a notebook

## The same map in plain Lonboard

kharita does not replace Lonboard; it writes the Lonboard layers for you. The classified map above, by hand, is roughly:

```python
import numpy as np
from lonboard import Map, PolygonLayer

density = states["pop"] / states["area_km2"]
breaks = np.quantile(density, [0.2, 0.4, 0.6, 0.8])
palette = np.array([[255, 255, 178], [254, 204, 92], [253, 141, 60], [240, 59, 32], [189, 0, 38]], dtype=np.uint8)
colors = palette[np.digitize(density, breaks)]
layer = PolygonLayer.from_geopandas(states, get_fill_color=colors, get_line_color=[255, 255, 255], line_width_min_pixels=1)
Map(layer)
```

and then a legend, a title, missing values, a basemap that does not cover your data with labels, and the same again for the next map. `kh.layer(gdf, style)` returns the native Lonboard layers if you want to keep building your own `lonboard.Map`.

## Not for

- Static images for print (PNG, PDF) or print layouts: use QGIS, Cartopy or matplotlib.
- Raster analysis: kharita draws vector data, shaded relief and imagery tiles, but does not process rasters.
- Map projections other than Web Mercator, and hatch or pattern fills.

## Status

Pre-release (0.0.x). The style language, classification, legends, basemaps, labels, contours and imagery are built and tested (about 1,000 tests on Windows and Linux, Python 3.11 to 3.13). The style syntax may still change before 0.1.0. Bugs and confusing error messages are the most useful feedback.

## Credits

- Colour ramps and their licences: [`kharita/data/NOTICE.md`](kharita/data/NOTICE.md).
- Basemaps: [OpenFreeMap](https://openfreemap.org), © [OpenMapTiles](https://openmaptiles.org), data © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors. Elevation: [Mapzen Terrain Tiles](https://registry.opendata.aws/terrain-tiles/). Imagery: Sentinel-2 cloudless by [EOX IT Services GmbH](https://s2maps.eu) (contains modified Copernicus Sentinel data). Each map shows its own credits.
- Demo and gallery data: [`data/README.md`](data/README.md) and [`examples/README.md`](examples/README.md).
- Built on [Lonboard](https://github.com/developmentseed/lonboard) by Development Seed.

## Development

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev,demo,terrain]"
pytest
```

After changing a utility, run `python tools/make_cheatsheet.py` to refresh the cheat sheet.

The documentation site:

```bash
python -m pip install -e ".[docs]"
playwright install chromium
python tools/make_screenshots.py    # draws every docs map
mkdocs serve                        # http://127.0.0.1:8000
```

## Licence

MIT
