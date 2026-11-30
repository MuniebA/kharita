<p class="kh-kicker">Basemaps</p>

# Relief and buildings

<p class="kh-lead">Shaded terrain and the basemap's own buildings, drawn under your data.</p>

## Quick reference

<!-- kh:ref relief,buildings -->
<div class="kh-ref" markdown>

| Utility | Does | Example |
| --- | --- | --- |
| `relief-soft`<br>`relief-sharp`<br>`relief-tint`<br>`relief-steps` | Shaded terrain under a kharita basemap | `relief-soft`<br>`relief-sharp`<br>`relief-tint` |
| `buildings-flat`<br>`buildings-3d`<br>`buildings-none`<br>`buildings-<colour>` | Basemap building footprints from zoom 13, and their colour | `buildings-flat`<br>`buildings-3d`<br>`buildings-none` |

</div>
<!-- /kh -->

| Relief | Draws |
| --- | --- |
| `relief-soft` | one-light hillshade |
| `relief-sharp` | light from four directions, which brings out ridges |
| `relief-tint` | colour by height (hypsometric tint) with a soft shade |
| `relief-steps` | flat colour bands by height, like terraces |

Relief eases off as you zoom in. It needs a kharita theme; with no basemap set, it picks `paper`.

<!-- kh:example relief-tint -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![relief-tint](../assets/maps/relief-tint.jpg){ loading=lazy }

<a class="kh-live" href="../../live/relief-tint.html">Open live map</a>
</div>

```python
kh.map(marra, "preset-topo basemap-paper relief-tint")
```

</div>
<!-- /kh -->

<!-- kh:example relief-sharp -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![relief-sharp](../assets/maps/relief-sharp.jpg){ loading=lazy }

<a class="kh-live" href="../../live/relief-sharp.html">Open live map</a>
</div>

```python
kh.map(marra, "basemap-midnight relief-sharp stroke-[elevation] ramp-thermal scheme-linear width-[weight] width-max-1.8",
       legend={"title": "Elevation, m"})
```

</div>
<!-- /kh -->

## Buildings

`buildings-flat` shows footprints from zoom 13 (the default on themes), `buildings-3d` raises them to their mapped height and tilts the camera, `buildings-none` hides them, and `buildings-amber-100` recolours them.
