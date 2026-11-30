<p class="kh-kicker">Styling data</p>

# Fill and opacity

<p class="kh-lead">The inside colour of polygons and points: one colour, or a colour from your data.</p>

## Quick reference

<!-- kh:ref fill,opacity,null,highlight -->
<div class="kh-ref" markdown>

| Utility | Does | Example |
| --- | --- | --- |
| `fill-<colour>`<br>`fill-[<expr>]` | Constant fill colour, or colour by data | `fill-indigo-600`<br>`fill-indigo-600/70`<br>`fill-white` |
| `opacity-<0-100>` | Whole-layer opacity | `opacity-80`<br>`opacity-0`<br>`opacity-100` |
| `null-<colour>` | Colour for missing values (default gray-300) | `null-gray-300`<br>`null-zinc-200/60` |
| `highlight-<colour>` | Colour of the feature under the mouse | `highlight-amber-400`<br>`highlight-amber-400/80` |

</div>
<!-- /kh -->

## One colour

<!-- kh:example fill-constant -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![fill-constant](../assets/maps/fill-constant.jpg){ loading=lazy }

<a class="kh-live" href="../../live/fill-constant.html">Open live map</a>
</div>

```python
kh.map(states, "basemap-paper fill-teal-600/60 stroke-white stroke-1")
```

</div>
<!-- /kh -->

Any colour from the [palette](../colour/palette.md), with `/opacity`, or a hex colour in brackets:

<!-- kh:example fill-hex -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![fill-hex](../assets/maps/fill-hex.jpg){ loading=lazy }

<a class="kh-live" href="../../live/fill-hex.html">Open live map</a>
</div>

```python
kh.map(states, "basemap-paper fill-[#0f766e]/70 stroke-[#134e4a] stroke-1")
```

</div>
<!-- /kh -->

## Colour by data

Put a column, a ratio or a scaled column in brackets. See [Classification](classification.md) for ramps and schemes.

<!-- kh:example fill-data -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![fill-data](../assets/maps/fill-data.jpg){ loading=lazy }

<a class="kh-live" href="../../live/fill-data.html">Open live map</a>
</div>

```python
kh.map(states, "basemap-paper fill-[density] ramp-ylorrd scheme-q5 stroke-white",
       legend={"title": "People per km2"})
```

</div>
<!-- /kh -->

## Missing values

Rows with no value, a division by zero or an infinity are drawn in `null-gray-300` and counted as "No data" in the legend. Change the colour with `null-zinc-200/60`.

## Hover colour

`highlight-amber-400` colours the feature under the mouse.

## Whole-layer opacity

`opacity-80` fades the whole layer, outlines included. To fade only the fill, put the opacity on the colour: `fill-teal-600/60`.
