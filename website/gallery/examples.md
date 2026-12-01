---
title: Python map examples on open data
---

<p class="kh-kicker">Gallery</p>

# Examples

<p class="kh-lead">Seven notebooks on open data, each running top to bottom. They live in the repository's <code>examples/</code> folder and download their data on first run.</p>

| Notebook | Shows | Data |
| --- | --- | --- |
| [01 Sudan by state](https://github.com/MuniebA/kharita/blob/main/examples/01_sudan_states.ipynb) | print choropleth, dark 3D, circles over colour, two classifications side by side | 2008 census; geoBoundaries names |
| [02 Central Khartoum](https://github.com/MuniebA/kharita/blob/main/examples/02_khartoum_city.ipynb) | roads by class and rank, street names, 3D buildings, streets over imagery | Overture Maps |
| [03 Earthquakes](https://github.com/MuniebA/kharita/blob/main/examples/03_earthquakes.ipynb) | circles by strength, colour by depth, labels, glow | USGS |
| [04 Food insecurity](https://github.com/MuniebA/kharita/blob/main/examples/04_food_security.ipynb) | IPC phase per state by the 20% rule, share in crisis | IPC via HDX |
| [05 US unemployment](https://github.com/MuniebA/kharita/blob/main/examples/05_us_unemployment.ipynb) | county choropleth, classes around the national rate | BLS, Census |
| [06 Power plants](https://github.com/MuniebA/kharita/blob/main/examples/06_power_plants.ipynb) | 35,000 plants by fuel and capacity; Sudan on imagery | WRI |
| [07 Jebel Marra in relief](https://github.com/MuniebA/kharita/blob/main/examples/07_terrain.ipynb) | contours as a topographic map, over imagery, by detail level | Mapzen; Sentinel-2 |

## Power plants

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

## Earthquakes

<!-- kh:example earthquakes -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![earthquakes](../assets/maps/earthquakes.jpg){ loading=lazy }

<a class="kh-live" href="../../live/earthquakes.html">Open live map</a>
</div>

```python
kh.map(quakes, "theme-midnight size-[strength] size-max-16 fill-[depth_km] ramp-[amber-300,rose-500,violet-600] scheme-[70,300]",
       legend={"title": "Depth", "labels": ["Shallow", "Intermediate", "Deep"]}, title="Earthquakes, last 30 days")
```

</div>
<!-- /kh -->
