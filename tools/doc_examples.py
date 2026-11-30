"""Every map shown in the documentation: one id, the data it needs, and the code a reader copies.

tools/make_site.py writes each example into its page; tools/make_screenshots.py runs the code
and saves a picture and a live page for it. The code is the single source for both.
"""

# Shared data, loaded once by the screenshot tool; the docs show only the example code
DATA = {
    "states": '''import geopandas as gpd
states = gpd.read_file("data/processed/sudan_states.gpkg")
adm1 = gpd.read_file("https://media.githubusercontent.com/media/wmgeolab/geoBoundaries/main/releaseData/gbOpen/SDN/ADM1/geoBoundaries-SDN-ADM1_simplified.geojson")
named = states.assign(geometry=states.representative_point()).sjoin(adm1[["shapeName", "geometry"]], how="left")
states["name"] = named[~named.index.duplicated()]["shapeName"].reindex(states.index).fillna(states["key"])
centres = states.assign(geometry=states.representative_point())''',
    "roads": '''import geopandas as gpd
roads = gpd.read_file("data/processed/khartoum_roads.gpkg")
major = roads[roads["rank"] >= 4]
site = gpd.GeoDataFrame(geometry=[roads.to_crs(32636).union_all().centroid.buffer(900)], crs=32636).to_crs(4326)''',
    "buildings": '''import geopandas as gpd
buildings = gpd.read_file("data/processed/khartoum_buildings.gpkg")''',
    "quakes": '''import geopandas as gpd
quakes = gpd.read_file("https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/2.5_month.geojson")
quakes["depth_km"] = quakes.geometry.z
quakes["geometry"] = quakes.geometry.force_2d()
quakes["strength"] = 10 ** (quakes["mag"] / 2)''',
    "plants": '''import geopandas as gpd
import pandas as pd
table = pd.read_csv("https://raw.githubusercontent.com/wri/global-power-plant-database/master/output_database/global_power_plant_database.csv", usecols=["country_long", "name", "capacity_mw", "latitude", "longitude", "primary_fuel"])
plants = gpd.GeoDataFrame(table, geometry=gpd.points_from_xy(table["longitude"], table["latitude"]), crs=4326)
sudan_plants = plants[plants["country_long"] == "Sudan"]''',
    "marra": '''import kharita as kh
marra = kh.contours((24.0, 12.75, 24.5, 13.15), interval=100)
index = marra[marra["index"]]''',
}

BASEMAP_NAMES = ("light", "dark", "fiord", "paper", "midnight", "mono", "neon", "topo", "muted",
                 "silver", "charcoal", "ink", "poster", "satellite", "hybrid", "terrain")

EXAMPLES = {
    "first-map": ("states", '''kh.map(states, "theme-paper fill-[pop/area_km2] ramp-ylorrd scheme-q5 stroke-white",
       legend={"title": "People per km2"}, title="Population density")'''),
    "fill-constant": ("states", '''kh.map(states, "basemap-paper fill-teal-600/60 stroke-white stroke-1")'''),
    "fill-data": ("states", '''kh.map(states, "basemap-paper fill-[density] ramp-ylorrd scheme-q5 stroke-white",
       legend={"title": "People per km2"})'''),
    "fill-hex": ("states", '''kh.map(states, "basemap-paper fill-[#0f766e]/70 stroke-[#134e4a] stroke-1")'''),
    "scheme-linear": ("states", '''kh.map(states, "basemap-paper fill-[density] scheme-linear ramp-viridis stroke-white",
       legend={"title": "People per km2"})'''),
    "scheme-breaks": ("states", '''kh.map(states, "basemap-paper fill-[density] scheme-[10,25,50] ramp-orrd stroke-white",
       legend={"title": "People per km2"})'''),
    "scheme-div": ("states", '''kh.map(states, "basemap-paper fill-[density] scheme-div-[25] ramp-heatwave stroke-white",
       legend={"title": "People per km2, centred on 25"})'''),
    "scheme-cat": ("plants", '''kh.map(sudan_plants, "basemap-muted fill-[primary_fuel] scheme-cat ramp-kiln size-8 stroke-white",
       colors={"Hydro": "sky-500"}, legend={"title": "Main fuel"})'''),
    "legend-bar": ("states", '''kh.map(states, "basemap-paper fill-[pop] ramp-teal scheme-q5 stroke-white",
       legend={"title": "Population", "style": "bar"})'''),
    "stroke-lines": ("roads", '''kh.map(roads, "basemap-muted stroke-[road_class] ramp-set2 width-[rank] width-max-5",
       legend={"title": "Road class"})'''),
    "dash": ("states", '''kh.map(states, "basemap-paper fill-transparent stroke-slate-700 stroke-1.5 dash-4-2")'''),
    "size": ("states", '''kh.map(centres, "theme-paper size-[pop] size-max-34 fill-rose-500/60 stroke-white stroke-1",
       title="Population by state")'''),
    "halo": ("states", '''kh.map(states, "theme-midnight fill-transparent stroke-cyan-300 stroke-1 halo-cyan-400/60")'''),
    "glow": ("quakes", '''kh.map(quakes, "theme-neon fill-fuchsia-400/50 size-3 glow legend-none")'''),
    "mask": ("roads", '''m = kh.Map(basemap="silver")
m.add(roads, "stroke-[road_class] ramp-zoning width-[rank] width-max-3 legend-none")
m.add(site, "fill-transparent stroke-[#e6745c] stroke-2 mask-white/85")
m'''),
    "labels-polygons": ("states", '''kh.map(states, "theme-paper fill-[density] ramp-ylorrd scheme-q5 stroke-white label-[name]",
       legend={"title": "People per km2"})'''),
    "labels-lines": ("roads", '''kh.map(major, "basemap-muted stroke-rose-500 width-[rank] width-max-4 label-[name] legend-none")'''),
    "tooltip": ("states", '''kh.map(states, "basemap-paper fill-[density] ramp-blues stroke-white tooltip-[name,pop,density]")'''),
    "extrude": ("states", '''kh.map(states, "theme-midnight fill-[pop] ramp-plasma scheme-q5 extrude-[pop]",
       legend={"title": "Population", "fmt": "{:,.0f}"})'''),
    "buildings-3d": ("buildings", '''tallest = buildings["height_m"].max()
kh.map(buildings, f"theme-midnight fill-[height_m] ramp-magma scheme-linear extrude-[height_m] extrude-max-{tallest:.0f}",
       legend={"title": "Height, m"})'''),
    "title-basic": ("states", '''kh.map(states, "theme-paper fill-[density] ramp-ylorrd scheme-q5 stroke-white",
       title="Population density", subtitle="Sudan by state, 2008 census",
       source="U.S. Census Bureau via HDX")'''),
    "title-editorial": ("roads", '''kh.map(roads, "theme-silver stroke-[road_class] ramp-zoning width-[rank] width-max-3",
       title="Street *types.*", kicker="Layer 08: Streets",
       subtitle="Who each street is for, from footpaths to through traffic.",
       title_style="above bg-transparent shadow-none p-0 font-serif text-5xl accent-[#e6745c]",
       legend={"counts": False, "title": ""}, legend_style="below flex-row bg-transparent shadow-none p-0")'''),
    "title-dark": ("states", '''kh.map(states, "theme-charcoal fill-[density] ramp-terracotta scheme-q5",
       title="Density: *where people* crowd", subtitle="People per km2, 2008",
       title_style="bottom-left uppercase font-black text-3xl accent-[#d97a5c] rounded-none w-96",
       legend={"style": "bar", "title": "People per km2"}, legend_style="top-right rounded-none")'''),
    "legend-places": ("states", '''kh.map(states, "theme-paper fill-[density] ramp-ylorrd scheme-q5 stroke-white",
       title="Population density", title_style="top-center text-2xl",
       legend={"style": "bar"}, legend_style="bottom-center bg-white/80 bg-blur")'''),
    "legend-glass": ("states", '''kh.map(states, "theme-midnight fill-[density] ramp-viridis scheme-q5",
       legend={"title": "People per km2"},
       legend_style="middle-right bg-slate-900/40 bg-blur text-white border-white/20 rounded-2xl")'''),
    "shape-circle": ("buildings", '''mixed = buildings.assign(mix=[i % 5 for i in range(len(buildings))])
kh.map(mixed, "theme-poster fill-[mix] scheme-cat ramp-poster-warm stroke-transparent legend-none",
       shape="circle", title="Khartoum", title_style="bottom-left bg-white font-[Caveat] text-4xl")'''),
    "relief-tint": ("marra", '''kh.map(marra, "preset-topo basemap-paper relief-tint")'''),
    "relief-sharp": ("marra", '''kh.map(marra, "basemap-midnight relief-sharp stroke-[elevation] ramp-thermal scheme-linear width-[weight] width-max-1.8",
       legend={"title": "Elevation, m"})'''),
    "elements": ("states", '''kh.map(states, "basemap-paper water-sky-300 land-[#f5f5f4] roads-none borders-rose-400 fill-transparent stroke-slate-500")'''),
    "hybrid": ("roads", '''kh.map(roads, "basemap-hybrid stroke-[road_class] ramp-set2 width-[rank] width-max-4 legend-none")'''),
    "contours": ("marra", '''m = kh.Map(title="Jebel Marra", subtitle="Contours every 100 m")
m.add(marra, "preset-topo basemap-topo parks-none")
m.add(index, "stroke-transparent label-[elevation] legend-none")
m'''),
    "contours-imagery": ("marra", '''kh.map(marra, "basemap-hybrid stroke-amber-200/90 width-[weight] width-max-1.6 legend-none")'''),
    "power-plants": ("plants", '''FUELS = {"Coal": "zinc-400", "Oil": "amber-700", "Gas": "orange-400", "Nuclear": "fuchsia-400",
         "Hydro": "sky-400", "Wind": "teal-300", "Solar": "yellow-300"}
kh.map(plants, "theme-midnight fill-[primary_fuel] size-[capacity_mw] size-max-16 stroke-transparent",
       colors=FUELS, order=list(FUELS), legend={"title": "Main fuel"}, title="Power plants by fuel")'''),
    "earthquakes": ("quakes", '''kh.map(quakes, "theme-midnight size-[strength] size-max-16 fill-[depth_km] ramp-[amber-300,rose-500,violet-600] scheme-[70,300]",
       legend={"title": "Depth", "labels": ["Shallow", "Intermediate", "Deep"]}, title="Earthquakes, last 30 days")'''),
}
for _name in BASEMAP_NAMES:
    EXAMPLES[f"basemap-{_name}"] = ("states", f'''kh.map(states, "basemap-{_name} fill-[density] scheme-q5 stroke-white/60 legend-none")''')
