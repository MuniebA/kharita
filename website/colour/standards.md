<p class="kh-kicker">Colour</p>

# Standard palettes

<p class="kh-lead">Palettes where each value has an official colour and label: food security phases, land cover classes and land use.</p>

Standard palettes never invent colours. A value outside the standard is grouped as "other".

## IPC food security phases

```python
kh.map(states, "fill-[phase] ramp-ipc scheme-cat")
```

| Value | Label | Colour |
| --- | --- | --- |
| 1 | Minimal | `#cdfacd` |
| 2 | Stressed | `#fae61e` |
| 3 | Crisis | `#e67800` |
| 4 | Emergency | `#c80000` |
| 5 | Famine | `#640000` |

The gallery's [food insecurity example](../gallery/examples.md) classifies Sudan's states from IPC data on HDX by the IPC's 20% rule.

## ESA WorldCover land cover

`ramp-worldcover` maps WorldCover codes 10 to 100 (tree cover, shrubland, grassland, cropland, built-up, bare, snow, water, wetland, mangroves, moss) to their official colours and names.

## Land use

`ramp-landuse` covers residential, commercial, retail, industrial, institutional, education, medical, civic, religious, park, recreation, agriculture, transportation, utilities, mixed, vacant and water, after the APA land-based classification colours.
