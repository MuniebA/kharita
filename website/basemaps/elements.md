<p class="kh-kicker">Basemaps</p>

# Map elements

<p class="kh-lead">Recolour or hide each part of a kharita basemap with one word.</p>

## Quick reference

<!-- kh:ref land,water,rivers,parks,roads,streets,borders,admin,labels -->
<div class="kh-ref" markdown>

| Utility | Does | Example |
| --- | --- | --- |
| `land-<colour>` | Colour of the basemap's ground | `land-stone-100`<br>`land-[#d4d4d8]` |
| `water-<colour>` | Colour of the basemap's sea and lakes | `water-sky-200`<br>`water-[#d4d4d8]` |
| `rivers-<colour>`<br>`rivers-none` | Colour of the basemap's rivers and canals, or none to hide it | `rivers-sky-400`<br>`rivers-[#d4d4d8]`<br>`rivers-none` |
| `parks-<colour>`<br>`parks-none` | Colour of the basemap's parks and vegetation, or none to hide it | `parks-emerald-100`<br>`parks-[#d4d4d8]`<br>`parks-none` |
| `roads-<colour>`<br>`roads-none` | Colour of the basemap's major roads, or none to hide it | `roads-amber-200`<br>`roads-[#d4d4d8]`<br>`roads-none` |
| `streets-<colour>`<br>`streets-none` | Colour of the basemap's minor streets, or none to hide it | `streets-stone-200`<br>`streets-[#d4d4d8]`<br>`streets-none` |
| `borders-<colour>`<br>`borders-none` | Colour of the basemap's country borders, or none to hide it | `borders-slate-500`<br>`borders-[#d4d4d8]`<br>`borders-none` |
| `admin-<colour>`<br>`admin-none` | Colour of the basemap's state and province borders, or none to hide it | `admin-slate-300`<br>`admin-[#d4d4d8]`<br>`admin-none` |
| `labels-none`<br>`labels-<colour>` | Hide or recolour the place labels of a kharita basemap | `labels-none`<br>`labels-slate-700` |

</div>
<!-- /kh -->

<!-- kh:example elements -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![elements](../assets/maps/elements.jpg){ loading=lazy }

<a class="kh-live" href="../../live/elements.html">Open live map</a>
</div>

```python
kh.map(states, "basemap-paper water-sky-300 land-[#f5f5f4] roads-none borders-rose-400 fill-transparent stroke-slate-500")
```

</div>
<!-- /kh -->

Elements need a kharita theme; on `light`, `dark` or `fiord` they raise an error that names the fix. `land-` also recolours the halo around place names so they stay crisp. `parks-none` hides park and woodland areas, which can show as pale shapes on some themes.
