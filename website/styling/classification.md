---
title: "Classify map data: quantiles, intervals and breaks"
---

<p class="kh-kicker">Styling data</p>

# Classification

<p class="kh-lead">How values become colours: the ramp picks the colours, the scheme groups the values.</p>

## Quick reference

<!-- kh:ref ramp,scheme -->
<div class="kh-ref" markdown>

| Utility | Does | Example |
| --- | --- | --- |
| `ramp-<name>[-r]` | Colour ramp for data; -r reverses it | `ramp-viridis`<br>`ramp-viridis-r`<br>`ramp-ylorrd` |
| `scheme-q<k>`<br>`scheme-e<k>`<br>`scheme-[b1,b2]`<br>`scheme-linear`<br>`scheme-cat`<br>`scheme-div` | How data values are grouped into colour classes, or scheme-linear for none | `scheme-q5`<br>`scheme-e4`<br>`scheme-[10,50,100]` |

</div>
<!-- /kh -->

## Schemes

| Scheme | Groups values | Best for |
| --- | --- | --- |
| `scheme-q5` | into 5 classes with the same number of features each (3 to 9) | most choropleths; every colour gets used |
| `scheme-e5` | into 5 equal steps of the range | evenly spread data; values people compare as numbers |
| `scheme-[10,25,50]` | at breaks you choose | thresholds that mean something, such as policy limits |
| `scheme-linear` | not at all: colour runs smoothly | continuous surfaces and gradients |
| `scheme-div`, `scheme-div-[25]` | 7 symmetric classes around 0 or a value | above and below an average or a target |
| `scheme-cat` | one colour per value | names, types, codes |

Quantiles with many tied values give fewer classes, with a warning. Categories beyond twelve are grouped as "other".

## Quantiles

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

## No classes

<!-- kh:example scheme-linear -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![scheme-linear](../assets/maps/scheme-linear.jpg){ loading=lazy }

<a class="kh-live" href="../../live/scheme-linear.html">Open live map</a>
</div>

```python
kh.map(states, "basemap-paper fill-[density] scheme-linear ramp-viridis stroke-white",
       legend={"title": "People per km2"})
```

</div>
<!-- /kh -->

## Your own breaks

<!-- kh:example scheme-breaks -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![scheme-breaks](../assets/maps/scheme-breaks.jpg){ loading=lazy }

<a class="kh-live" href="../../live/scheme-breaks.html">Open live map</a>
</div>

```python
kh.map(states, "basemap-paper fill-[density] scheme-[10,25,50] ramp-orrd stroke-white",
       legend={"title": "People per km2"})
```

</div>
<!-- /kh -->

## Diverging

<!-- kh:example scheme-div -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![scheme-div](../assets/maps/scheme-div.jpg){ loading=lazy }

<a class="kh-live" href="../../live/scheme-div.html">Open live map</a>
</div>

```python
kh.map(states, "basemap-paper fill-[density] scheme-div-[25] ramp-heatwave stroke-white",
       legend={"title": "People per km2, centred on 25"})
```

</div>
<!-- /kh -->

`scheme-div` keeps the classes symmetric around the centre. On skewed data, where most values sit on one side, use your own breaks around the centre with a diverging ramp, as the [US unemployment example](../gallery/examples.md) does.

## Categories

<!-- kh:example scheme-cat -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![scheme-cat](../assets/maps/scheme-cat.jpg){ loading=lazy }

<a class="kh-live" href="../../live/scheme-cat.html">Open live map</a>
</div>

```python
kh.map(sudan_plants, "basemap-muted fill-[primary_fuel] scheme-cat ramp-kiln size-8 stroke-white",
       colors={"Hydro": "sky-500"}, legend={"title": "Main fuel"})
```

</div>
<!-- /kh -->

## Compare two schemes

```python
kh.compare(
    kh.map(states, "basemap-paper fill-[density] ramp-ylorrd scheme-q5", legend={"title": "Quantiles"}),
    kh.map(states, "basemap-paper fill-[density] ramp-ylorrd scheme-e5", legend={"title": "Equal intervals"}),
)
```
