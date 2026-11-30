<p class="kh-kicker">Title and legend</p>

# Titles

<p class="kh-lead">A title card with a kicker, title, subtitle and source, placed anywhere and styled with Tailwind words.</p>

## Keywords

| Keyword | Shows |
| --- | --- |
| `title=` | the title; `*starred*` words take the accent colour |
| `subtitle=` | a quieter line under the title |
| `source=` | a small "Source:" line under a rule |
| `kicker=` | a small uppercase line above the title, with an accent dot |
| `title_style=` | a [card style](cards.md): place, background, type |

All work on `kh.map` and `kh.Map`. An exported page takes the title as its browser tab name.

## Basic

<!-- kh:example title-basic -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![title-basic](../assets/maps/title-basic.jpg){ loading=lazy }

<a class="kh-live" href="../../live/title-basic.html">Open live map</a>
</div>

```python
kh.map(states, "theme-paper fill-[density] ramp-ylorrd scheme-q5 stroke-white",
       title="Population density", subtitle="Sudan by state, 2008 census",
       source="U.S. Census Bureau via HDX")
```

</div>
<!-- /kh -->

## Editorial: above the map, with an accent word

The site-report look: the title sits above the map in a large serif with one word in coral, a kicker line on top, and the legend runs in a row under the map.

<!-- kh:example title-editorial -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![title-editorial](../assets/maps/title-editorial.jpg){ loading=lazy }

<a class="kh-live" href="../../live/title-editorial.html">Open live map</a>
</div>

```python
kh.map(roads, "theme-silver stroke-[road_class] ramp-zoning width-[rank] width-max-3",
       title="Street *types.*", kicker="Layer 08: Streets",
       subtitle="Who each street is for, from footpaths to through traffic.",
       title_style="above bg-transparent shadow-none p-0 font-serif text-5xl accent-[#e6745c]",
       legend={"counts": False, "title": ""}, legend_style="below flex-row bg-transparent shadow-none p-0")
```

</div>
<!-- /kh -->

## Bold on dark

`uppercase`, `italic`, weights and `tracking-` touch the title line only; the subtitle and source keep their normal case.

<!-- kh:example title-dark -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![title-dark](../assets/maps/title-dark.jpg){ loading=lazy }

<a class="kh-live" href="../../live/title-dark.html">Open live map</a>
</div>

```python
kh.map(states, "theme-charcoal fill-[density] ramp-terracotta scheme-q5",
       title="Density: *where people* crowd", subtitle="People per km2, 2008",
       title_style="bottom-left uppercase font-black text-3xl accent-[#d97a5c] rounded-none w-96",
       legend={"style": "bar", "title": "People per km2"}, legend_style="top-right rounded-none")
```

</div>
<!-- /kh -->
