<p class="kh-kicker">Reference</p>

# What kharita is not for

<p class="kh-lead">Use another tool for these, at least for now.</p>

| Task | Use instead |
| --- | --- |
| Static images for print, PDF layouts, atlases | QGIS, Cartopy, matplotlib (PNG export is planned for v0.2) |
| Raster analysis: band maths, reprojection, zonal statistics | rasterio, xarray, rioxarray (raster display is planned for v0.3) |
| Map projections other than Web Mercator | Cartopy, matplotlib |
| Hatch and pattern fills | QGIS; `dash-` outlines work as a stand-in (hatching is planned for v0.4) |
| Editing geometries | QGIS, geopandas |
| Web apps with many users | MapLibre or deck.gl directly; Streamlit support is planned for v0.2 |
