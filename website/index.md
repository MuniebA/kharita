---
title: Designed maps for Python from one style string
hide:
  - navigation
---

<div class="kh-hero" markdown>
<p class="kh-kicker">kharita, the Tailwind of maps</p>

# Designed maps from one style string

<p class="kh-lead">kharita turns a GeoDataFrame and a short string of utilities into a classified, coloured, legended, titled map on a designed basemap. It is built on Lonboard, so the same string draws twenty states or a million points.</p>

[Get started](getting-started/installation.md){ .md-button .md-button--primary } [See the gallery](gallery/examples.md){ .md-button }
</div>

<!-- kh:example first-map -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![first-map](assets/maps/first-map.jpg){ loading=lazy }

<a class="kh-live" href="live/first-map.html">Open live map</a>
</div>

```python
kh.map(states, "theme-paper fill-[pop/area_km2] ramp-ylorrd scheme-q5 stroke-white",
       legend={"title": "People per km2"}, title="Population density")
```

</div>
<!-- /kh -->

## Why kharita

<div class="kh-grid" markdown>
<div class="kh-card" markdown>
### One string per map
`fill-[density] ramp-ylorrd scheme-q5` classifies, colours and builds the legend. Order does not matter; two words that set the same thing raise a clear error.
</div>
<div class="kh-card" markdown>
### Every colour by name
22 Tailwind families, any hex colour, about 150 named ramps from ColorBrewer, matplotlib, Crameri, cmocean and CARTOColors, and the IPC and WorldCover standards.
</div>
<div class="kh-card" markdown>
### Title and legend done
A title card, a legend with class counts, a bar or gradient legend, a size key and a height key, placed anywhere and styled with the same Tailwind words.
</div>
<div class="kh-card" markdown>
### Designed basemaps
Sixteen keyless basemaps: print paper, midnight, neon, topographic, poster, figure-ground, satellite. Recolour any part, add shaded relief or 3D buildings.
</div>
<div class="kh-card" markdown>
### Terrain built in
`kh.contours()` traces contour lines from open elevation tiles, generalised like a printed map, ready to style, label and lay over imagery.
</div>
<div class="kh-card" markdown>
### Share one file
`.to_html("map.html")` writes the whole map, title and legend into one page anyone can open.
</div>
</div>

## Start in five lines

```python
import geopandas as gpd
import kharita as kh

states = gpd.read_file("data/processed/sudan_states.gpkg")
kh.map(states, "theme-paper fill-[pop/area_km2] ramp-ylorrd scheme-q5 stroke-white", title="Population density")
```

Then read [Core concepts](getting-started/concepts.md), browse the [colour palette](colour/palette.md), or copy a recipe from the [gallery](gallery/recipes.md).
