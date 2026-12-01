---
title: Map labels that never overlap
---

<p class="kh-kicker">Styling data</p>

# Labels

<p class="kh-lead">Your own text on the map, placed so labels never overlap.</p>

## Quick reference

<!-- kh:ref label -->
<div class="kh-ref" markdown>

| Utility | Does | Example |
| --- | --- | --- |
| `label-[<col>]` | Your own labels from a column, placed by the map so they never overlap; needs a kharita basemap | `label-[name]`<br>`label-['state name']` |

</div>
<!-- /kh -->

## How labels are placed

| Geometry | Label sits |
| --- | --- |
| Polygons | at a point inside each polygon |
| Points | beside the point, never over it |
| Lines | along the line, following its curve |

Numbers get thousands separators and sensible decimals: 1200 becomes 1,200 and 50.50 becomes 50.5. Empty values get no label. The map hides labels that would overlap and shows them as you zoom in. Above 5,000 labels kharita warns.

Labels are drawn by the basemap, so they need a kharita basemap (any theme, not `light`, `dark` or `fiord`). They sit above your data and above the basemap's own place names.

<!-- kh:example labels-polygons -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![labels-polygons](../assets/maps/labels-polygons.jpg){ loading=lazy }

<a class="kh-live" href="../../live/labels-polygons.html">Open live map</a>
</div>

```python
kh.map(states, "theme-paper fill-[density] ramp-ylorrd scheme-q5 stroke-white label-[name]",
       legend={"title": "People per km2"})
```

</div>
<!-- /kh -->

## Along lines

<!-- kh:example labels-lines -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![labels-lines](../assets/maps/labels-lines.jpg){ loading=lazy }

<a class="kh-live" href="../../live/labels-lines.html">Open live map</a>
</div>

```python
kh.map(major, "basemap-muted stroke-rose-500 width-[rank] width-max-4 label-[name] legend-none")
```

</div>
<!-- /kh -->

## Label only some features

Add a second layer with the features to label and `stroke-transparent` or `fill-transparent`, as the [contours](../terrain/contours.md) page does for index lines.
