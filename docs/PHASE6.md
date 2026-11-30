# Phase 6: Symbols, labels, contours and the gallery

**Status:** 6a, 6b and 6c passed on the laptop; 6d and 6e built 30 Nov 2026, 1,005 tests passing. Phase 6 closes once `notebooks/06d_layout_and_designs.ipynb` and the docs site pass. Phase 7 (release) next.

## Goal

Cover the map types the scenario plan needs that colour alone cannot: proportional symbols, line width by data, dashed lines, your own labels, and topographic contours. Then show every scenario in a gallery before release.

## What was built (6a)

| Change | Where |
| --- | --- |
| `size-[col]`, `size-max-<px>`: point radius by data, scaled by area (square root), so a value twice as big draws a circle twice the area | `binder.py` `_radius`, `adapter.py` |
| `width-[col]`, `width-max-<px>`: line or outline width by data, linear, never under 0.5 px | `binder.py` `_width`, `adapter.py` |
| `dash-<on>` and `dash-<on>-<off>`: dashed lines and outlines (Lonboard PathStyleExtension) | `adapter.py` `_dashed` |
| `label-[col]`: your own labels drawn by the basemap above the data; polygons at a point inside, points beside, lines along the line; numbers formatted (1,200; 50.5) | `maps.py`, `basemaps.py` |
| Legend keys: nested circles for size, three line weights for width | `legend.py` `size_block`, `width_block` |
| `basemap-topo`: white ground, warm tints, brown hillshade, like a printed topographic sheet | `basemaps.py` |
| `kh.contours(where, interval, zoom, index_every, smooth, below_sea)`: contour lines from the Mapzen terrain tiles as a GeoDataFrame with `elevation`, `index` and `weight` | `terrain.py` |
| `preset-topo`: brown contours, index lines twice the weight | `registry.py` |
| `terrain` extra: `pip install kharita[terrain]` (contourpy, Pillow) | `pyproject.toml` |

## Decisions

- Contours moved forward from v0.3 into Phase 6, at the user's request after the 05d check (a topographic reference image).
- Contours are data, not a basemap layer: `kh.contours` returns lines, so they are styled, coloured, labelled and exported like any other layer.
- Interval: chosen for about 20 lines over the area's height range, rounded to 1, 2, 2.5 or 5 times a power of ten. Every fifth line is an index contour, the usual cartographic convention.
- Zoom: the most detailed zoom that needs at most 16 tiles (capped at 13); a hard limit of 64 tiles stops accidental huge downloads.
- A light Gaussian blur (sigma 1 pixel) before tracing removes the stair steps of the 8-bit tiles; `smooth=0` turns it off.
- Size and width need a column: `width-3` stays an error that points to `stroke-3`. `size-` on polygons is an error that names `representative_point()`.
- Labels need a kharita basemap, because they are drawn by MapLibre (Lonboard has no text layer). Above 5,000 labels kharita warns.
- Dashes on points warn and are ignored.

## Tests

`test_phase6.py`, 32 cases: area scaling, negative sizes, width floor, polygon outline widths, legends, dash parsing and layers, label sources, placement and number formatting, labels refused on hosted basemaps, the label limit, the topo theme, and contours traced from a synthetic cone tile (levels, index lines, weights, clipping, interval choice, `preset-topo` widths, zoom choice, smoothing, bad bounds).

## How to verify

```
pip install -e .[dev,demo,terrain]
pytest -q
```

Then run `notebooks/06d_layout_and_designs.ipynb` (6d and 6e), `06c_gallery_check.ipynb`, which runs every example, and `06a` and `06b` for the earlier features (needs `00` and `00b` data, and internet for the elevation tiles), and fill in the results table.

## 6a check (`notebooks/06a_symbols_labels_contours.ipynb`)

All 9 tests passed. Munieb's notes: contours in F and G were busy, with many tiny loops and jagged edges, unlike published topographic maps; the Red Sea hills (H) gave 662 lines. He asked to see the topographic map next to satellite imagery, and contours combined with the Phase 5 relief designs.

Cause: contours were traced from tiles blurred by only one pixel. At zoom 9 to 10 a tile pixel is 150 to 300 m, and the 90 m source data is resampled into it, so small bumps and resampling steps each became a line. Printed maps generalise contours; 6a did not. Sudan's terrain is not the problem: the Red Sea hills are genuinely rugged, and the noise was in the data and the missing generalisation.

## What was built (6b)

| Change | Where |
| --- | --- |
| Contour generalisation: blur in metres (at least 300 m, or a three-hundredth of the area's width), drop lines shorter than eight blur widths, simplify, then round with two passes of corner cutting | `terrain.py` `blur_metres`, `_clean`, `_chaikin` |
| `detail="low" | "medium" | "high"` on `kh.contours`; `smooth=` now sets the blur in metres, 0 for raw lines; the blur used is in `attrs["smooth"]` | `terrain.py` |
| `basemap-satellite` (imagery only) and `basemap-hybrid` (imagery with roads, borders and labels); relief, elements, data labels and 3D buildings work on both | `basemaps.py` |
| `kh.imagery(year or URL, attribution=)`: Sentinel-2 cloudless years, or your own tile provider | `basemaps.py` |
| `kh.compare(m1, m2, ...)`: maps side by side, panning and zooming together (pulled forward from v0.2) | `maps.py` |

## Decisions (6b)

- Generalisation is measured in metres, not tile pixels, so the same area looks the same at any zoom. Checked by eye on a real 90 m elevation model: medium keeps ridges and valleys and drops about four in five lines.
- Imagery is Sentinel-2 cloudless 2016 by EOX (CC BY-SA 4.0, any use with credit). Newer years are CC BY-NC-SA, so they are opt-in through `kh.imagery(year)`. Esri World Imagery needs an ArcGIS account, so it is not used.
- Satellite maps skip flat building footprints (the imagery shows the roofs) and the ground-colour warning (the ground is a photo).
- `kh.compare` links views through the Python kernel, so linking works in a live notebook, not in exported HTML.

## 6b check (`notebooks/06b_contours_satellite_compare.ipynb`)

All 8 tests passed: detail levels, topographic map beside imagery, contours over the Phase 5 relief designs, imagery with relief, the Red Sea hills (194 lines, down from 662), city data on imagery, two imagery years, export.

Munieb's question about the yellow box near Jebel Marra corrected an earlier finding. It is not a gap in the elevation tiles, as noted in 05b and 6a: it is a park or vegetation area in the OpenStreetMap vector tiles, which every theme draws in its `parks` colour (pale yellow on `topo`, cream on `paper`). It shows in every theme with land fills and is absent on satellite maps, which skip those layers. `parks-none` hides it; the gallery's topographic maps use it.

## What was built (6c)

| Change | Where |
| --- | --- |
| Gallery: seven notebooks on open data, each running top to bottom and downloading its own data into `data/raw/` | `examples/`, `examples/README.md` |
| Cheat sheet generated from the registry, with a test that fails when it falls out of date | `kharita/cheatsheet.py`, `tools/make_cheatsheet.py`, `docs/CHEATSHEET.md`, `tests/test_cheatsheet.py` |
| README: pitch, install from GitHub, what a style can say, the same map in plain Lonboard, not-for list, status, credits | `README.md` |
| Circles sized by data never shrink below 1 pixel for values above zero, so small power plants still show beside the largest | `binder.py` |
| Circle-size key: labels step down when circles are close, so they never overlap | `legend.py` |
| `theme-` lists every theme, including topo, satellite and hybrid | `registry.py` |
| Runner that executes every example and reports status, warnings and time | `notebooks/06c_gallery_check.ipynb` |

| Example | Shows | Data |
| --- | --- | --- |
| 01 Sudan by state | Print choropleth, dark 3D, circles over colour, quantiles beside equal intervals | 2008 census; names from geoBoundaries (OCHA, CC BY 3.0 IGO) |
| 02 Central Khartoum | Roads by class and rank, street names, buildings at true height, streets over imagery | Overture Maps |
| 03 Earthquakes | Circles by strength, colour by depth class, labels, glow | USGS feed, public domain |
| 04 Food insecurity | IPC phase per state by the 20% rule with the official colours; share in Phase 3 or worse | IPC via HDX |
| 05 US unemployment | County choropleth, classes around the national rate, quantiles beside fixed breaks | BLS and Census via plotly/datasets |
| 06 Power plants | 35,000 points, fixed fuel colours, sized by capacity; Sudan's plants on imagery | Global Power Plant Database, WRI, CC BY 4.0 |
| 07 Jebel Marra in relief | Topographic map, imagery side by side, detail levels, coloured contours over relief | Mapzen Terrain Tiles; Sentinel-2 cloudless |

## Decisions (6c)

- Examples live in `examples/`, separate from the phase check notebooks, so the README can link to them and they ship as documentation.
- Each example downloads into `data/raw/` once and reuses the copy. HDX file links change with each IPC update, so example 04 asks HDX's open API for the current link of `ipc_sdn_level1_long_latest.csv` (state totals, latest analysis), falling back to the area file; if HDX cannot be reached it says which file to download by hand. The file format was checked against the test fixtures of OCHA's HDX IPC scraper, and the computed share in Phase 3 or worse matched the file's own 3+ figures.
- IPC states are classified by the IPC's 20% rule: the most severe phase that at least 20% of people are in, counting worse phases ([FEWS NET](https://fews.net/about/integrated-phase-classification)). The notebook says this is a simplification: Famine also needs malnutrition and mortality evidence, and IPC classifies smaller areas than states.
- The US diverging map uses breaks set by hand around 4.9%. `scheme-div` makes classes symmetric around the centre, which on skewed data like unemployment leaves classes with negative rates and puts 90% of counties in the middle.
- Earthquakes are sized by 10 to the power of half the magnitude, so a magnitude 7 circle is about 13 times as wide as a magnitude 2.5 one; sized by magnitude itself it would be less than twice as wide.
- Tested here on real data for Sudan names, US counties and power plants; the USGS feed, IPC CSV and elevation tiles were not reachable from the build machine and were tested with stand-ins in their published shapes.

## 6c check (`notebooks/06c_gallery_check.ipynb`)

The runner reported all seven examples ok with no warnings, after example 04 was changed to download the IPC file through HDX's API. Every example, the README and the cheat sheet passed by eye in VS Code, and example 06 ran in Colab installed from GitHub, with the title card and legend in their corners.

One failure: in JupyterLab, examples 01, 04 and 05 showed the title card and legend above the map instead of over it. JupyterLab wraps the Lonboard map in an extra element, so the map never received the grid position the cards share, and the grid pushed it to a second row. Fixed by a CSS rule on the frame (`.kh-frame>*`) that puts every direct child in the same cell whatever wraps it. Reproduced and checked in JupyterLab 4.6 with ipywidgets 8.1: before, the map's grid area was `auto`; after, the map and both cards sit in cell 1 / 1. Needs a check on the laptop.

## Plan added 30 Nov 2026

Before Phase 7, Munieb asked for: seven analysis features (buffer, overlay, proximity, network, density, terrain, change detection), legend and title customisation (place anywhere, background, transparency, font), the designs and colours of the 41 images in the project's example 2 folder, and full documentation in the style of the Tailwind CSS docs. The analysis features and the full design study went into the roadmap (v0.2 to v0.5); layout controls, the example 2 themes and palettes (6d) and the docs site (6e) were built now, so the docs cover them.

## What was built (6d)

| Change | Where |
| --- | --- |
| Card style strings for the title and the legend: Tailwind words for background, blur, text colour and size, Google Fonts, weight, italic, uppercase, tracking, corners, border, shadow, padding, width, opacity, alignment, accent colour, `flex-row` | `kharita/cards.py` |
| `title_style=`, `legend_style=` (first layer wins), `kicker=`, `*accent*` words in titles; on a title card, type words touch the title line only | `maps.py`, `legend.py` |
| Ten places: eight on the map plus `above` and `below`; `legend-tc`, `-bc`, `-ml`, `-mr`, `-below` utilities | `maps.py`, `spec.py`, `registry.py` |
| `legend={"counts": False}` and row legends | `legend.py` |
| `mask-<colour>`: cover everything outside a layer's polygons | `adapter.py`, `registry.py` |
| `shape="circle"` and `"rounded"`, `backdrop=`, credits moved outside a circle | `maps.py` |
| Themes `silver`, `charcoal`, `ink`, `poster` (buildings in a mixed palette picked by height) | `basemaps.py`, `spec.py` |
| Palettes `skyline`, `pollen`, `coral`, `terracotta`, `lilac`, `blush`, `zoning`, `kiln`, `poster-warm`, `poster-lemon`, `poster-lagoon`, sampled from the images | `tools/make_ramps.py`, `data/ramps.json` |
| `kh.CardStyleError` | `errors.py` |
| Each map in a notebook gets its own frame class, so maps with different layouts on one page do not clash | `maps.py` |

## What was built (6e)

| Change | Where |
| --- | --- |
| MkDocs Material site in the Tailwind docs style: kicker above each title, quick-reference tables, example cards with the picture over the code, colour swatches, ramp gallery; 38 pages | `mkdocs.yml`, `website/` |
| Generated blocks (examples, quick reference, palette, ramps, basemaps, cheat sheet, API) kept current by `tools/make_site.py`, with a drift test | `tools/make_site.py`, `tests/test_site.py` |
| 50 docs examples in one registry, the single source for page code and pictures | `tools/doc_examples.py` |
| `tools/make_screenshots.py`: draws each example as a JPEG and a live page; skips ones already drawn, retries a slow page once, and refreshes the pages even after a failure | `tools/` |
| GitHub Action that draws the maps, builds and publishes to GitHub Pages | `.github/workflows/docs.yml` |
| Build hook that drops "Open live map" where no live page was drawn (maps whose data stays on the laptop) | `tools/docs_hooks.py` |
| `docs` extra: MkDocs Material, Playwright | `pyproject.toml` |

## Decisions (6d, 6e)

- Card styles reuse Tailwind's words and scales (text sizes 12 to 60 px, spacing in 4 px steps), so the title and legend are styled the way the map is.
- A card style's position beats the `legend-` utility; in a multi-layer map the first `legend_style` wins, like the other map-wide settings.
- The example 2 palettes are kharita originals (MIT): colours sampled from the images, not copied files.
- Live maps are about 5 MB each, so they are drawn when the site is published, not committed; the JPEG previews are committed.
- Material for MkDocs reaches end of life in May 2027; its successor Zensical reads the same `mkdocs.yml`.
- The 50 examples were built here without a browser (stand-in data where the source was unreachable); their pictures must be drawn on the laptop or by the Action.

## Known issues

- Labels follow MapLibre collision rules, so some are hidden when crowded; zoom in to see them.
- Contours at the edge of the box are clipped, not closed.
- Imagery stops getting sharper past zoom 14 (10 m Sentinel-2 pixels).
