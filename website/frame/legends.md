---
title: Map legends in Python, placed and styled anywhere
---

<p class="kh-kicker">Title and legend</p>

# Legends

<p class="kh-lead">Every layer that colours, sizes, widens or raises by data gets a legend block; one card holds them all.</p>

## Quick reference

<!-- kh:ref legend -->
<div class="kh-ref" markdown>

| Utility | Does | Example |
| --- | --- | --- |
| `legend-none`<br>`legend-<tl\|tc\|tr\|ml\|mr\|bl\|bc\|br>`<br>`legend-below` | Hide the legend or choose where it sits: a corner, an edge centre, or below the map | `legend-none`<br>`legend-br`<br>`legend-tc` |

</div>
<!-- /kh -->

## Options

`legend=` takes what the legend says; `legend_style=` takes how it looks and where it sits.

| `legend=` key | Does |
| --- | --- |
| `title` | the heading; defaults to the column or expression |
| `fmt` | a number format for class edges, such as `"{:,.0f}"` or `"{:.0%}"` |
| `labels` | your own text, one per class (two or three ticks for `scheme-linear`) |
| `note` | a small line under the block |
| `style` | `"list"` (default) or `"bar"`, a compact bar with the edges under it |
| `counts` | `False` hides the class counts |

## A bar legend

<!-- kh:example legend-bar -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![legend-bar](../assets/maps/legend-bar.jpg){ loading=lazy }

<a class="kh-live" href="../../live/legend-bar.html">Open live map</a>
</div>

```python
kh.map(states, "basemap-paper fill-[pop] ramp-teal scheme-q5 stroke-white",
       legend={"title": "Population", "style": "bar"})
```

</div>
<!-- /kh -->

## Anywhere on the map

Eight places inside the map, plus `below`. The `legend-` utility picks a place in the style string; `legend_style=` can also set it, and wins.

<!-- kh:example legend-places -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![legend-places](../assets/maps/legend-places.jpg){ loading=lazy }

<a class="kh-live" href="../../live/legend-places.html">Open live map</a>
</div>

```python
kh.map(states, "theme-paper fill-[density] ramp-ylorrd scheme-q5 stroke-white",
       title="Population density", title_style="top-center text-2xl",
       legend={"style": "bar"}, legend_style="bottom-center bg-white/80 bg-blur")
```

</div>
<!-- /kh -->

## Glass

<!-- kh:example legend-glass -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![legend-glass](../assets/maps/legend-glass.jpg){ loading=lazy }

<a class="kh-live" href="../../live/legend-glass.html">Open live map</a>
</div>

```python
kh.map(states, "theme-midnight fill-[density] ramp-viridis scheme-q5",
       legend={"title": "People per km2"},
       legend_style="middle-right bg-slate-900/40 bg-blur text-white border-white/20 rounded-2xl")
```

</div>
<!-- /kh -->

## Keys added for you

| Layer uses | Key |
| --- | --- |
| `size-[...]` | three nested circles with their values |
| `width-[...]` | three line samples |
| `extrude-[...]` | a height note: what height shows and how tall the tallest is |
| `scheme-linear` | a gradient with low, middle and high ticks |

## Your own Lonboard map

`kh.legend(gdf, style, title="Population")` returns the legend card as HTML to place yourself.
