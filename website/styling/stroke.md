<p class="kh-kicker">Styling data</p>

# Stroke and lines

<p class="kh-lead">Outlines of polygons and points, and the colour, width and dashes of lines.</p>

## Quick reference

<!-- kh:ref stroke,width,dash -->
<div class="kh-ref" markdown>

| Utility | Does | Example |
| --- | --- | --- |
| `stroke-<colour>`<br>`stroke-<pixels>`<br>`stroke-[<expr>]` | Outline or line colour, its width in pixels, or line colour by data | `stroke-white`<br>`stroke-slate-300/50`<br>`stroke-1` |
| `width-[<expr>]`<br>`width-max-<pixels>` | Line or outline width by data, the widest set by width-max | `width-[rank]`<br>`width-[flow/1000]`<br>`width-max-10` |
| `dash-<on>-<off>`<br>`dash-<n>` | Dashed lines and outlines, in line widths | `dash-4-2`<br>`dash-3`<br>`dash-1.5-1` |

</div>
<!-- /kh -->

## Colour and width

`stroke-white stroke-1` gives polygons a one-pixel white outline. On a line layer, `stroke-` is the line itself, and `stroke-[road_class]` colours lines by data.

## Width by data

`width-[rank]` makes line width follow a column: the widest line is `width-max` pixels (default 8) and no line is thinner than half a pixel. The legend adds a line-width key.

<!-- kh:example stroke-lines -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![stroke-lines](../assets/maps/stroke-lines.jpg){ loading=lazy }

<a class="kh-live" href="../../live/stroke-lines.html">Open live map</a>
</div>

```python
kh.map(roads, "basemap-muted stroke-[road_class] ramp-set2 width-[rank] width-max-5",
       legend={"title": "Road class"})
```

</div>
<!-- /kh -->

## Dashes

`dash-4-2` draws 4 units on, 2 off, in multiples of the line width; `dash-3` is 3 on, 3 off. Dashes apply to lines and outlines, the way disputed borders and planned routes are drawn.

<!-- kh:example dash -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![dash](../assets/maps/dash.jpg){ loading=lazy }

<a class="kh-live" href="../../live/dash.html">Open live map</a>
</div>

```python
kh.map(states, "basemap-paper fill-transparent stroke-slate-700 stroke-1.5 dash-4-2")
```

</div>
<!-- /kh -->
