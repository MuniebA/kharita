# Changelog

All notable changes to kharita are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow the policy below.

## Versioning and the style syntax

kharita's public interface is the style language (the utility words such as `fill-[pop]` and `scheme-q5`, the card style words for titles and legends) and the functions in `kh.__all__`.

- **Before 1.0**, a minor release (0.2, 0.3) may rename or change a utility. A patch release (0.1.1) never does: it only fixes bugs, error messages and documentation.
- **Every change to the syntax is listed here** under *Changed* or *Removed*, with the old and the new spelling side by side.
- **Old spellings keep working for one minor release**, with a `KharitaWarning` that names the new spelling. They are removed in the release after.
- **From 1.0**, the syntax changes only in a major release (2.0).
- New utilities, ramps, basemaps and themes can arrive in any minor release.

## [Unreleased]

## [0.1.0] - 2026-11-30

The first release.

### Added

**The style language**

- One string per map: `kh.map(gdf, "fill-[pop] ramp-viridis scheme-q5 stroke-white")`, or `kh.Map()` with `.add()` for several layers.
- Fill and stroke from a constant (`fill-teal-600/60`, `fill-[#0f766e]`) or a column, including arithmetic (`fill-[pop/area_km2]`).
- Classification: quantiles (`scheme-q5`), equal intervals (`scheme-e5`), your own breaks (`scheme-[10,25,50]`), diverging around a midpoint (`scheme-div-[0]`), unclassed (`scheme-linear`) and categories (`scheme-cat`, `colors=`, `order=`).
- Symbols and lines by data: `size-[...]`, `width-[...]`, dashes (`dash-4-2`), halo and glow, 3D extrusion (`extrude-[...]`), missing-value and hover colours.
- Labels that never overlap (`label-[name]`) on polygons, lines and points, and hover tooltips (`tooltip-[a,b]`).
- Presets (`preset-topo`) and your own with `kh.define()`.
- Errors that point at the word and suggest the fix; `kh.explain()`, `kh.help()`, `kh.validate()`.

**Colour**

- The Tailwind palette (22 families, 11 shades) with opacity (`rose-500/60`) and any hex colour.
- 149 named ramps: ColorBrewer, matplotlib, Crameri, cmocean, CARTOColors, the IPC food-insecurity phases, ESA WorldCover land cover, and kharita's own, each checked for even lightness and colour-blind safety; ramps built from Tailwind colours (`ramp-[amber-300,rose-500]`).
- `kh.ramps()`, `kh.colors()`, `kh.palette()`, `kh.check_ramp()`.

**Legends, titles and layout**

- Legends with class counts, as swatches, a gradient bar, a size key or a line-width key; `legend={"counts": False}` and row legends.
- Title cards with subtitle, source, kicker line and `*accent*` words.
- Card styles for the title and the legend in Tailwind words (`title_style=`, `legend_style=`): ten places (eight on the map, `above` and `below`), background and blur, text colour and size, Google Fonts, weight, italic, uppercase, corners, border, shadow, padding, width, opacity.
- `mask-<colour>` to fade everything outside a site; `shape="circle"` and `"rounded"`.
- `kh.compare()` for side-by-side linked maps; export to one HTML file with `.to_html()`.

**Basemaps and terrain**

- Sixteen basemaps and themes with no API key: light, dark, fiord, paper, midnight, mono, neon, topo, muted, silver, charcoal, ink, poster, satellite, hybrid, terrain.
- Shaded relief (`relief-tint`, `relief-sharp`), 2D and 3D buildings, and recolourable water, land, roads, borders and parks.
- Sentinel-2 cloudless imagery by year with `kh.imagery()`.
- `kh.contours()`: contour lines from open elevation tiles, generalised for the zoom (`detail=`).

**Documentation**

- The documentation site at [kharita.space](https://kharita.space) with 50 drawn examples, and seven example notebooks on open data.

[Unreleased]: https://github.com/MuniebA/kharita/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/MuniebA/kharita/releases/tag/v0.1.0
