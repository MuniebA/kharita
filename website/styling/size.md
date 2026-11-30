<p class="kh-kicker">Styling data</p>

# Circles by size

<p class="kh-lead">Proportional symbols: the area of each circle grows with the value.</p>

## Quick reference

<!-- kh:ref size -->
<div class="kh-ref" markdown>

| Utility | Does | Example |
| --- | --- | --- |
| `size-<pixels>`<br>`size-[<expr>]`<br>`size-max-<pixels>` | Point radius in pixels, or circles sized by data (area grows with the value) | `size-6`<br>`size-2.5`<br>`size-[pop]` |

</div>
<!-- /kh -->

## Sized by data

`size-[pop]` scales the circle's area, not its radius, so a value twice as big looks twice as big. The largest circle has a radius of `size-max` pixels (default 24). Values above zero never shrink below one pixel; zero and negative values are not drawn, with a warning. The legend adds three nested circles.

`centres` here is `states.assign(geometry=states.representative_point())`: circles need points, and `representative_point()` always falls inside its polygon.

<!-- kh:example size -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![size](../assets/maps/size.jpg){ loading=lazy }

<a class="kh-live" href="../../live/size.html">Open live map</a>
</div>

```python
kh.map(centres, "theme-paper size-[pop] size-max-34 fill-rose-500/60 stroke-white stroke-1",
       title="Population by state")
```

</div>
<!-- /kh -->

## Colour and size together

Colour and size can show two different columns:

<!-- kh:example power-plants -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![power-plants](../assets/maps/power-plants.jpg){ loading=lazy }

<a class="kh-live" href="../../live/power-plants.html">Open live map</a>
</div>

```python
FUELS = {"Coal": "zinc-400", "Oil": "amber-700", "Gas": "orange-400", "Nuclear": "fuchsia-400",
         "Hydro": "sky-400", "Wind": "teal-300", "Solar": "yellow-300"}
kh.map(plants, "theme-midnight fill-[primary_fuel] size-[capacity_mw] size-max-16 stroke-transparent",
       colors=FUELS, order=list(FUELS), legend={"title": "Main fuel"}, title="Power plants by fuel")
```

</div>
<!-- /kh -->

## Points of one size

`size-6` draws every point with a 6-pixel radius.
