<p class="kh-kicker">Project</p>

# Roadmap

<p class="kh-lead">Where kharita is going after 0.1.</p>

| Version | Theme | Highlights |
| --- | --- | --- |
| 0.1 | Style language, design system, documentation | everything on this site; release to PyPI and five user tests |
| 0.2 | Aggregation, flows, time, vector analysis | hexbins, heatmaps, arcs, trips, sliders, bivariate, small multiples, PNG export, right-to-left labels; buffer, overlay, spatial join, proximity, density |
| 0.3 | Terrain and raster | rasters, land cover, Tanaka contours, ridgelines, point clouds; slope, aspect, profiles, viewsheds |
| 0.4 | Cartographic and abstract | cartograms, hatching, icons, callouts, north arrow, locator inset, figure-ground and poster presets |
| 0.5 | Networks, change, urban form | isochrones, routes, centrality; change detection; urban morphology from building footprints |

## Analysis

| Analysis | API | Version |
| --- | --- | --- |
| Buffer | `kh.buffer(gdf, 500)`, `kh.rings(gdf, [500, 1000])` | 0.2 |
| Overlay | `kh.overlay(a, b, how="intersection")`, `kh.clip` | 0.2 |
| Spatial join | `kh.join(points, areas, count="n")` | 0.2 |
| Proximity | `kh.nearest(a, b)`, `kh.within`, `kh.voronoi` | 0.2 |
| Density | `kh.hexbin`, `kh.grid`, `kh.kde` | 0.2 |
| Terrain | `kh.slope`, `kh.aspect`, `kh.profile`, `kh.viewshed` | 0.3 |
| Network | `kh.isochrones`, `kh.route`, `kh.centrality` | 0.5 |
| Change detection | `kh.change`, `kh.diff`, swipe compare | 0.5 |
| Urban form | `kh.urban.tessellate`, `.coverage`, `.typology` | 0.5 |

Every analysis returns a GeoDataFrame, so results are styled with the same strings.
