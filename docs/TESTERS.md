# Testing kharita 0.1

Thank you for helping. This takes about 30 minutes. There is one task, and the most useful thing you can send back is every place you got stuck, however small.

## Before you start

- Use your own data: any shapefile, GeoPackage, GeoJSON or CSV with coordinates that you know well. A map you would actually make is better than a demo.
- Do not ask anyone for help during the task, including the author. Use only the [documentation](https://kharita.space), `kh.help()` and the error messages. Where you would have asked, write it down instead: that is the finding.
- Any notebook works: Jupyter, JupyterLab, VS Code or Google Colab.

## Install

```bash
pip install kharita
```

In Google Colab, run `!pip install kharita` in the first cell. Python 3.11 or newer.

Install it before you start Jupyter. If you install it from inside a running notebook and the map shows as text like `VBox(children=...)`, stop Jupyter, start it again and reload the page. That one is known, so you do not need to report it.

## The task

Make a **classified map of your own data**: areas, points or lines coloured by one of your columns, in a few classes, with a legend and a title, on a basemap that suits it. Then save it as an HTML page with `.to_html("my_map.html")` and open the page in your browser.

Stop when you have a map you would be happy to show someone, or after 45 minutes, whichever comes first.

A starting point, if you want one:

```python
import geopandas as gpd
import kharita as kh

gdf = gpd.read_file("your_file.gpkg")
kh.map(gdf, "fill-[your_column] scheme-q5")
```

## While you work

Keep a note open. Each time you stop to think, search the docs, read an error twice or try something that does not work, write one line:

- what you were trying to do
- what you typed
- what happened
- what got you unstuck, if anything

## Send it back

Open a [tester feedback form](https://github.com/MuniebA/kharita/issues/new?template=tester_feedback.yml) (it needs a free GitHub account) and paste your notes, your final code and a screenshot of the map. If you would rather not use GitHub, email the same to the author.

Your data stays with you: send only the code and a screenshot.
