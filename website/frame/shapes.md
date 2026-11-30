<p class="kh-kicker">Title and legend</p>

# Shapes and side by side

<p class="kh-lead">Crop a map to a circle for a poster, or set two maps side by side.</p>

## Circle

`shape="circle"` crops the map to the largest circle that fits, the round poster look. The page around it takes `backdrop=` or the theme's ground colour, and the map's credits move outside the circle. `shape="rounded"` rounds the corners instead.

<!-- kh:example shape-circle -->
<div class="kh-example" markdown>
<div class="kh-preview" markdown>
![shape-circle](../assets/maps/shape-circle.jpg){ loading=lazy }

<a class="kh-live" href="../../live/shape-circle.html">Open live map</a>
</div>

```python
mixed = buildings.assign(mix=[i % 5 for i in range(len(buildings))])
kh.map(mixed, "theme-poster fill-[mix] scheme-cat ramp-poster-warm stroke-transparent legend-none",
       shape="circle", title="Khartoum", title_style="bottom-left bg-white font-[Caveat] text-4xl")
```

</div>
<!-- /kh -->

## Side by side

```python
kh.compare(map_a, map_b)              # linked: pan or zoom one, both move
kh.compare(map_a, map_b, map_c, link=False)
```

Linking runs in the notebook's Python kernel, so it works in a live notebook, not in an exported page.
