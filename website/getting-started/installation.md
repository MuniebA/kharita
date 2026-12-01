---
title: Install kharita, a Python map library
---

<p class="kh-kicker">Getting started</p>

# Installation

<p class="kh-lead">Install kharita into the Python environment your notebooks use.</p>

## Install

```bash
pip install kharita
```

It needs Python 3.11 or newer and brings numpy, geopandas and Lonboard with it. The latest code, before it is released, installs from GitHub with `pip install "kharita @ git+https://github.com/MuniebA/kharita"`.

## Optional extras

| Extra | Adds | Needed for |
| --- | --- | --- |
| `terrain` | contourpy, Pillow | `kh.contours()` |
| `demo` | overturemaps | downloading city roads and buildings in the gallery notebooks |
| `docs` | MkDocs Material, Playwright | building this site and its map pictures |
| `dev` | pytest, ruff, JupyterLab | working on kharita itself |

```bash
pip install "kharita[terrain]"
```

## Check it works

```python
import kharita as kh

print(kh.__version__)       # 0.1.0
kh.help()                  # every utility, one line each
kh.explain("fill-[pop] ramp-viridis scheme-q5")   # what a style compiles to
```

## Where maps show

Maps display in Jupyter, JupyterLab, VS Code notebooks and Google Colab. In Colab, run `!pip install kharita` in a cell first. Exported pages open in any modern browser.

!!! warning "Map shows as text, like `VBox(children=...)`"
    Jupyter loads its support for interactive maps when it starts. If you installed kharita from inside a running notebook (`%pip install kharita`), stop Jupyter and start it again, then reload the page. Restarting the kernel is not enough. In VS Code, reload the window. Colab needs no restart.

!!! note "Internet"
    Basemaps, relief, satellite imagery and elevation tiles stream from open servers, so maps need internet when they are drawn. Your data stays in your notebook.

## For development

```bash
git clone https://github.com/MuniebA/kharita
cd kharita
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev,demo,terrain]"
pytest
```
