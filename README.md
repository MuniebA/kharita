<p align="center">
  <a href="https://kharita.space"><img src="https://raw.githubusercontent.com/MuniebA/kharita/main/docs/images/hero.jpg" alt="kharita: designed maps from one style string" width="100%"></a>
</p>

<p align="center">
  <a href="https://pypi.org/project/kharita/"><img src="https://img.shields.io/pypi/v/kharita?color=0ea5e9&label=pypi" alt="PyPI version"></a>
  <a href="https://pypi.org/project/kharita/"><img src="https://img.shields.io/pypi/pyversions/kharita?color=0ea5e9" alt="Python versions"></a>
  <a href="https://github.com/MuniebA/kharita/actions/workflows/ci.yml"><img src="https://github.com/MuniebA/kharita/actions/workflows/ci.yml/badge.svg" alt="Tests"></a>
  <a href="https://kharita.space"><img src="https://github.com/MuniebA/kharita/actions/workflows/docs.yml/badge.svg" alt="Docs"></a>
  <a href="https://github.com/MuniebA/kharita/blob/main/LICENSE"><img src="https://img.shields.io/badge/licence-MIT-0ea5e9" alt="MIT licence"></a>
</p>

<p align="center">
  <a href="https://kharita.space"><b>Documentation</b></a> ·
  <a href="https://kharita.space/gallery/examples/">Gallery</a> ·
  <a href="https://kharita.space/reference/cheatsheet/">Cheat sheet</a> ·
  <a href="https://github.com/MuniebA/kharita/blob/main/CHANGELOG.md">Changelog</a> ·
  <a href="https://github.com/MuniebA/kharita/issues/new/choose">Report a problem</a>
</p>

**kharita** is an open-source Python library for designed, interactive maps. It turns a GeoDataFrame and a short string of utilities into a classified, coloured, legended and titled map on a designed basemap, the way Tailwind CSS styles a web page. It is built on [Lonboard](https://github.com/developmentseed/lonboard), so the same string draws twenty states or a million points. *Kharita* (خريطة) is Arabic for map.

## Install

```bash
pip install kharita
```

Python 3.11 or newer. Maps show in Jupyter, JupyterLab, VS Code and Google Colab, and export to a single HTML file. For contour lines, add the terrain extra: `pip install "kharita[terrain]"`.

## Quick start

```python
import geopandas as gpd
import kharita as kh

url = "https://raw.githubusercontent.com/MuniebA/kharita/main/data/processed/sudan_states.gpkg"
states = gpd.read_file(url)

kh.map(states, "theme-paper fill-[pop/area_km2] ramp-ylorrd scheme-q5 stroke-white",
       legend={"title": "People per km2"}, title="Population density")
```

<p align="center">
  <img src="https://raw.githubusercontent.com/MuniebA/kharita/main/website/assets/maps/first-map.jpg" alt="Sudan population density by state, five quantile classes" width="88%">
</p>

That one call divides the data by area, sorts it into five quantile classes, colours them, draws a legend with the count in each class, adds a title card and picks a print-style basemap with place names above the data. Save it with `.to_html("map.html")`.

## Why kharita

- **One string per map.** Fill, outline, classes, ramp, symbols, labels, basemap and legend in one readable line, checked as you type with suggestions for typos.
- **Every colour by name.** The full Tailwind palette (`rose-500`, `slate-900/60`), hex values, and about 150 named ramps from ColorBrewer, matplotlib, Crameri, cmocean, CARTOColors, IPC and ESA WorldCover, each checked for colour-blind safety.
- **Title and legend done.** Placed anywhere on or around the map and styled with the same words: `title_style="top-center bg-slate-900/60 bg-blur text-white"`.
- **Designed basemaps.** Sixteen basemaps and themes with no API key (OpenFreeMap vector tiles and Sentinel-2 imagery), with shaded relief, 3D buildings, Sentinel-2 imagery and recolourable water, roads and borders.
- **Terrain built in.** `kh.contours()` traces contour lines from open elevation tiles, generalised for the zoom you need.
- **Lonboard underneath.** GPU rendering for large data, and `kh.layer()` returns plain Lonboard layers when you want to build your own map.

## Gallery

<table>
  <tr>
    <td width="33%"><a href="https://kharita.space/frame/titles/"><img src="https://raw.githubusercontent.com/MuniebA/kharita/main/website/assets/maps/title-dark.jpg" alt="Dark density map with a bold title card"></a></td>
    <td width="33%"><a href="https://kharita.space/gallery/examples/"><img src="https://raw.githubusercontent.com/MuniebA/kharita/main/website/assets/maps/power-plants.jpg" alt="World power plants by fuel and capacity"></a></td>
    <td width="33%"><a href="https://kharita.space/frame/shapes/"><img src="https://raw.githubusercontent.com/MuniebA/kharita/main/website/assets/maps/shape-circle.jpg" alt="Round poster map of Khartoum"></a></td>
  </tr>
  <tr>
    <td><b>Title cards</b><br><code>theme-charcoal ramp-terracotta</code></td>
    <td><b>Symbols by size</b><br><code>size-[capacity_mw] size-max-16</code></td>
    <td><b>Poster maps</b><br><code>theme-poster</code>, <code>shape="circle"</code></td>
  </tr>
  <tr>
    <td><a href="https://kharita.space/basemaps/relief/"><img src="https://raw.githubusercontent.com/MuniebA/kharita/main/website/assets/maps/relief-sharp.jpg" alt="Contours of Jebel Marra over shaded relief"></a></td>
    <td><a href="https://kharita.space/frame/legends/"><img src="https://raw.githubusercontent.com/MuniebA/kharita/main/website/assets/maps/legend-glass.jpg" alt="Frosted glass legend on a dark basemap"></a></td>
    <td><a href="https://kharita.space/gallery/examples/"><img src="https://raw.githubusercontent.com/MuniebA/kharita/main/website/assets/maps/earthquakes.jpg" alt="Earthquakes in the last 30 days by depth and strength"></a></td>
  </tr>
  <tr>
    <td><b>Relief and contours</b><br><code>relief-sharp ramp-thermal</code></td>
    <td><b>Legends anywhere</b><br><code>middle-right bg-blur</code></td>
    <td><b>Live data</b><br><code>fill-[depth_km] scheme-[70,300]</code></td>
  </tr>
  <tr>
    <td><a href="https://kharita.space/basemaps/satellite/"><img src="https://raw.githubusercontent.com/MuniebA/kharita/main/website/assets/maps/hybrid.jpg" alt="Khartoum streets over Sentinel-2 imagery"></a></td>
    <td><a href="https://kharita.space/terrain/contours/"><img src="https://raw.githubusercontent.com/MuniebA/kharita/main/website/assets/maps/contours-imagery.jpg" alt="Contour lines over satellite imagery"></a></td>
    <td><a href="https://kharita.space/styling/effects/"><img src="https://raw.githubusercontent.com/MuniebA/kharita/main/website/assets/maps/halo.jpg" alt="Glowing state outlines on a midnight basemap"></a></td>
  </tr>
  <tr>
    <td><b>Satellite imagery</b><br><code>basemap-hybrid</code></td>
    <td><b>Contours from open data</b><br><code>kh.contours(bbox)</code></td>
    <td><b>Halo and glow</b><br><code>halo-cyan-400/60</code></td>
  </tr>
</table>

Every picture links to its page in the documentation, with the code that draws it.

## Basemaps and themes

<p align="center">
  <img src="https://raw.githubusercontent.com/MuniebA/kharita/main/docs/images/basemaps.jpg" alt="Eight of the sixteen basemaps" width="100%">
</p>

`basemap-<name>` picks the map underneath; `theme-<name>` picks it and a matching colour ramp. Recolour any part of it with `water-sky-200`, `land-[#f5f5f4]`, `roads-none` or `borders-rose-400`. [All sixteen](https://kharita.space/basemaps/themes/).

## What a style can say

| You want | You write |
| --- | --- |
| Colour by a column, in classes | `fill-[pop] ramp-viridis scheme-q5` |
| A ratio, smooth colour, no classes | `fill-[pop/area] scheme-linear` |
| Your own class breaks | `scheme-[10,25,50]` or `scheme-div-[0]` around a midpoint |
| Categories with fixed colours | `fill-[fuel]` plus `colors={"Coal": "zinc-400"}` |
| Circles sized by data | `size-[capacity_mw] size-max-16` |
| Lines sized and dashed | `width-[rank] width-max-5 dash-4-2` |
| Labels that never overlap | `label-[name]` |
| Hover details | `tooltip-[name,pop]` |
| 3D | `extrude-[height_m]` |
| Spotlight a site | `mask-white/85` |
| Title and legend anywhere, styled | `title_style="top-center font-serif text-3xl"` |
| A designed basemap | `theme-midnight`, `basemap-paper relief-tint`, `basemap-hybrid` |

## Errors that tell you the fix

```text
StyleSyntaxError: ramp-virdis: Unknown ramp 'virdis'. Did you mean 'viridis'?
  fill-[pop] ramp-virdis
             ^^^^^^^^^^^

BindingError: Column 'popp' is not in the data. Closest: pop.
```

`kh.explain(style)` prints what each word will do, `kh.help()` lists every utility, and `kh.ramps()` and `kh.colors()` show the palettes in the notebook.

<details>
<summary><b>The same map in plain Lonboard</b></summary>

kharita does not replace Lonboard; it writes the Lonboard layers for you. The quick start, by hand, is roughly:

```python
import numpy as np
from lonboard import Map, PolygonLayer

density = states["pop"] / states["area_km2"]
breaks = np.quantile(density, [0.2, 0.4, 0.6, 0.8])
palette = np.array([[255, 255, 178], [254, 204, 92], [253, 141, 60],
                    [240, 59, 32], [189, 0, 38]], dtype=np.uint8)
colors = palette[np.digitize(density, breaks)]
layer = PolygonLayer.from_geopandas(states, get_fill_color=colors,
                                    get_line_color=[255, 255, 255], line_width_min_pixels=1)
Map(layer)
```

and then a legend, a title, missing values, a basemap that keeps place names above your data, and the same again for the next map.

</details>

## Documentation

- [Getting started](https://kharita.space/getting-started/installation/): install, a first map, the core ideas, notebooks and export
- [Colour](https://kharita.space/colour/palette/): the palette, every ramp, your own colours, standard palettes, accessibility
- [Styling data](https://kharita.space/styling/fill/): fill, stroke, classification, size, labels, tooltips, 3D
- [Title and legend](https://kharita.space/frame/titles/): card styles, positions, shapes, side-by-side maps
- [Reference](https://kharita.space/reference/cheatsheet/): cheat sheet, API, every error and its fix
- [Example notebooks](https://github.com/MuniebA/kharita/blob/main/examples/README.md): seven notebooks on open data, from earthquakes to Jebel Marra in relief

## Status

kharita 0.1 is an early release. The style language, classification, legends, basemaps, labels, contours and imagery are built and tested on Windows and Linux with Python 3.11 to 3.13 (about 1,000 tests). Until 1.0, a minor release (0.2, 0.3) may change the style syntax; every change is listed in the [changelog](https://github.com/MuniebA/kharita/blob/main/CHANGELOG.md) with the old and new spelling, and old spellings keep working with a warning for one minor release.

Next: hexagon bins, heatmaps, flows and time sliders (0.2), rasters and terrain (0.3), cartograms and map furniture (0.4). See the [roadmap](https://kharita.space/project/roadmap/).

kharita draws interactive web maps. For print layouts, PDF output, raster analysis or projections other than Web Mercator, use QGIS, Cartopy or matplotlib; [what kharita is not for](https://kharita.space/reference/not-for/).

## Contributing

Bug reports and confusing error messages are the most useful feedback at this stage. Open an [issue](https://github.com/MuniebA/kharita/issues/new/choose), or read [CONTRIBUTING.md](https://github.com/MuniebA/kharita/blob/main/CONTRIBUTING.md) to set up a development copy.

## Credits

- Built on [Lonboard](https://github.com/developmentseed/lonboard) by Development Seed.
- Basemaps: [OpenFreeMap](https://openfreemap.org), © [OpenMapTiles](https://openmaptiles.org), data © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors. Elevation: [Mapzen Terrain Tiles](https://registry.opendata.aws/terrain-tiles/). Imagery: Sentinel-2 cloudless by [EOX IT Services GmbH](https://s2maps.eu) (contains modified Copernicus Sentinel data). Each map shows its own credits.
- Colour ramps and their licences: [`kharita/data/NOTICE.md`](https://github.com/MuniebA/kharita/blob/main/kharita/data/NOTICE.md). Demo data: [`data/README.md`](https://github.com/MuniebA/kharita/blob/main/data/README.md).

## Licence

[MIT](https://github.com/MuniebA/kharita/blob/main/LICENSE) © 2026 Munieb Awad
