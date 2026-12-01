---
title: Satellite imagery basemaps for Python maps
---

<p class="kh-kicker">Basemaps</p>

# Satellite imagery

<p class="kh-lead">Cloud-free Sentinel-2 imagery under your data, with or without roads and labels.</p>

`basemap-satellite` shows imagery only; `basemap-hybrid` adds roads, borders and place names. Both take relief and 3D buildings; flat footprints are skipped because the imagery shows the roofs. Light colours such as `stroke-amber-200` read best on imagery.

<!-- kh:example hybrid -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![hybrid](../assets/maps/hybrid.jpg){ loading=lazy }

<a class="kh-live" href="../../live/hybrid.html">Open live map</a>
</div>

```python
kh.map(roads, "basemap-hybrid stroke-[road_class] ramp-set2 width-[rank] width-max-4 legend-none")
```

</div>
<!-- /kh -->

## Which imagery

| Call | Imagery | Licence |
| --- | --- | --- |
| default, `kh.imagery(2016)` | Sentinel-2 cloudless 2016 by EOX | CC BY-SA 4.0: any use with credit |
| `kh.imagery(2024)` (2017 to 2024) | newer, sharper mosaics | CC BY-NC-SA 4.0: non-commercial only |
| `kh.imagery("https://.../{z}/{x}/{y}.jpg", attribution="...")` | your own provider | theirs |

Imagery stops getting sharper past zoom 14 (10 m pixels). Esri World Imagery is not built in because its terms need an ArcGIS account; you can add it, or any provider you hold a key for, with your own URL.
