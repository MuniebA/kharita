<p class="kh-kicker">Styling data</p>

# Tooltips

<p class="kh-lead">Columns shown when the mouse is over a feature.</p>

## Quick reference

<!-- kh:ref tooltip -->
<div class="kh-ref" markdown>

| Utility | Does | Example |
| --- | --- | --- |
| `tooltip-[<col>,<col>]` | Columns shown when hovering | `tooltip-[name]`<br>`tooltip-[name,pop]`<br>`tooltip-['a,b',pop]` |

</div>
<!-- /kh -->

<!-- kh:example tooltip -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![tooltip](../assets/maps/tooltip.jpg){ loading=lazy }

<a class="kh-live" href="../../live/tooltip.html">Open live map</a>
</div>

```python
kh.map(states, "basemap-paper fill-[density] ramp-blues stroke-white tooltip-[name,pop,density]")
```

</div>
<!-- /kh -->

Numbers show thousands separators. Quote a column with a comma in its name: `tooltip-['a,b',pop]`.
