---
title: Basemaps and themes for Lonboard maps
---

<p class="kh-kicker">Basemaps</p>

# Basemaps and themes

<p class="kh-lead">Sixteen keyless basemaps. Themes are built by kharita, so every part can be recoloured and your data sits under the place names.</p>

## Quick reference

<!-- kh:ref basemap,theme -->
<div class="kh-ref" markdown>

| Utility | Does | Example |
| --- | --- | --- |
| `basemap-<name>` | Basemap: light, dark, fiord, paper, midnight, mono, neon, topo, muted, silver, charcoal, ink, poster, satellite, hybrid, terrain, none | `basemap-light`<br>`basemap-dark`<br>`basemap-fiord` |
| `theme-<name>` | Basemap and default ramp together: paper, midnight, mono, neon, topo, silver, charcoal, ink, poster, satellite, hybrid, or one added with kh.theme | `theme-paper`<br>`theme-midnight`<br>`theme-mono` |

</div>
<!-- /kh -->

`basemap-` picks the basemap only. `theme-` picks the basemap and the default ramp for your data together.

| Name | Look | Ramp with `theme-` |
| --- | --- | --- |
| `light` | light grey, hosted by OpenFreeMap (the default) | basemap only |
| `dark`, `fiord` | near black, slate blue; hosted | basemap only |
| `paper` | warm cream, print style | ylorrd |
| `midnight` | deep navy | viridis |
| `mono` | neutral greys | blues |
| `neon` | dark violet | plasma |
| `topo` | near white with warm tints, made for contours | terrain |
| `muted` | pale, no labels | basemap only |
| `silver` | quiet pale grey for site reports | skyline |
| `charcoal` | near black with slate water, for warm data | terracotta |
| `ink` | white ground, black buildings, no labels: figure-ground | blush |
| `poster` | cream, blue water, dark roads, buildings in a warm mix | poster-warm |
| `satellite`, `hybrid` | Sentinel-2 imagery; hybrid adds roads, borders and labels | plasma |
| `terrain` | paper with tinted relief | basemap only |
| `none` | nothing | basemap only |

With `basemap-` alone, data keeps the general default, `viridis`.

## Every basemap

<!-- kh:basemaps  -->
<div class="kh-grid" markdown>
<div class="kh-card" markdown>
![light](../assets/maps/basemap-light.jpg){ loading=lazy }

`basemap-light`
</div>
<div class="kh-card" markdown>
![dark](../assets/maps/basemap-dark.jpg){ loading=lazy }

`basemap-dark`
</div>
<div class="kh-card" markdown>
![fiord](../assets/maps/basemap-fiord.jpg){ loading=lazy }

`basemap-fiord`
</div>
<div class="kh-card" markdown>
![paper](../assets/maps/basemap-paper.jpg){ loading=lazy }

`basemap-paper`
</div>
<div class="kh-card" markdown>
![midnight](../assets/maps/basemap-midnight.jpg){ loading=lazy }

`basemap-midnight`
</div>
<div class="kh-card" markdown>
![mono](../assets/maps/basemap-mono.jpg){ loading=lazy }

`basemap-mono`
</div>
<div class="kh-card" markdown>
![neon](../assets/maps/basemap-neon.jpg){ loading=lazy }

`basemap-neon`
</div>
<div class="kh-card" markdown>
![topo](../assets/maps/basemap-topo.jpg){ loading=lazy }

`basemap-topo`
</div>
<div class="kh-card" markdown>
![muted](../assets/maps/basemap-muted.jpg){ loading=lazy }

`basemap-muted`
</div>
<div class="kh-card" markdown>
![silver](../assets/maps/basemap-silver.jpg){ loading=lazy }

`basemap-silver`
</div>
<div class="kh-card" markdown>
![charcoal](../assets/maps/basemap-charcoal.jpg){ loading=lazy }

`basemap-charcoal`
</div>
<div class="kh-card" markdown>
![ink](../assets/maps/basemap-ink.jpg){ loading=lazy }

`basemap-ink`
</div>
<div class="kh-card" markdown>
![poster](../assets/maps/basemap-poster.jpg){ loading=lazy }

`basemap-poster`
</div>
<div class="kh-card" markdown>
![satellite](../assets/maps/basemap-satellite.jpg){ loading=lazy }

`basemap-satellite`
</div>
<div class="kh-card" markdown>
![hybrid](../assets/maps/basemap-hybrid.jpg){ loading=lazy }

`basemap-hybrid`
</div>
<div class="kh-card" markdown>
![terrain](../assets/maps/basemap-terrain.jpg){ loading=lazy }

`basemap-terrain`
</div>
</div>
<!-- /kh -->

## Your own theme

```python
kh.theme("desert", base="paper", land="[#f3e5c8]", water="sky-200", ramp="lajolla")
```
