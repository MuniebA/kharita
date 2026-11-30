"""Fills the generated parts of the documentation site in website/, in place.

Pages mark generated blocks with HTML comments, for example

    <!-- kh:example first-map -->
    ...generated...
    <!-- /kh -->

Kinds: example <id>, ref <utility,utility>, colors, ramps, api, basemaps, cheatsheet.
Run after changing a utility, a ramp or an example:  python tools/make_site.py
"""

import inspect
import os
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from doc_examples import BASEMAP_NAMES, EXAMPLES  # noqa: E402

import kharita  # noqa: E402
from kharita.catalog import SOURCES, check_ramp  # noqa: E402
from kharita.cheatsheet import _signature, cheatsheet  # noqa: E402
from kharita.palette import FAMILIES, SHADES, load_colors, load_ramps  # noqa: E402
from kharita.registry import UTILITIES  # noqa: E402

SITE = ROOT / "website"
MAPS = "assets/maps"
LIVE = "live"
BLOCK = re.compile(r"<!-- kh:(\w+)\s*([^>]*?) -->\n.*?<!-- /kh -->", re.S)


def _rel(page: Path, target: str) -> str:
    # Link from a page to a file in the site, relative so MkDocs can resolve it
    return os.path.relpath(SITE / target, page.parent).replace(os.sep, "/")


def _live(page: Path, eid: str) -> str:
    # Raw HTML link to a live map: MkDocs leaves it alone, so it works whether or not the
    # live pages exist yet; the URL of a page is a folder unless the page is an index
    folder = page.relative_to(SITE).with_suffix("")
    depth = len(folder.parts) - (folder.name == "index")
    return f'<a class="kh-live" href="{"../" * depth}{LIVE}/{eid}.html">Open live map</a>'


def example(page: Path, eid: str) -> str:
    """A map preview with an open-live-map link, then the code that draws it."""
    if eid not in EXAMPLES:
        raise KeyError(f"{page.name}: no example '{eid}' in tools/doc_examples.py")
    _, code = EXAMPLES[eid]
    png = SITE / MAPS / f"{eid}.jpg"
    if png.exists():
        preview = f"![{eid}]({_rel(page, f'{MAPS}/{eid}.jpg')}){{ loading=lazy }}"
    else:
        preview = ('<div class="kh-missing">Preview not drawn yet: run '
                   "<code>python tools/make_screenshots.py</code></div>")
    live = _live(page, eid)
    return (f'<div class="kh-example" markdown>\n<div class="kh-preview" markdown>\n{preview}\n\n'
            f"{live}\n</div>\n\n```python\n{code}\n```\n\n</div>")


def ref(names: str) -> str:
    """Quick reference: every form of the utilities, what each does, examples."""
    rows = ['<div class="kh-ref" markdown>\n', "| Utility | Does | Example |",
            "| --- | --- | --- |"]
    for name in [n.strip() for n in names.split(",") if n.strip()]:
        u = UTILITIES[name]
        forms = "<br>".join(f"`{p.strip()}`" for p in u.syntax.split(" | "))
        examples = "<br>".join(f"`{e}`" for e in u.examples[:3])
        rows.append(f"| {forms.replace('|', chr(92) + '|')} | {u.description} | {examples} |")
    return "\n".join(rows) + "\n\n</div>"


def colors() -> str:
    """Every Tailwind family as a row of eleven swatches with shade and hex."""
    palette = load_colors()
    out = ['<div class="kh-palette">']
    for family in FAMILIES:
        cells = "".join(
            f'<div class="kh-swatch"><span style="background:{palette[family][s]}"></span>'
            f"<b>{s}</b><code>{palette[family][s]}</code></div>" for s in SHADES)
        out.append(f'<div class="kh-family"><div class="kh-family-name">{family}</div>'
                   f'<div class="kh-swatches">{cells}</div></div>')
    out.append("</div>")
    return "\n".join(out)


def ramps() -> str:
    """Every named ramp as a gradient, grouped by collection, with its checks."""
    data = load_ramps()
    groups: dict[str, list[str]] = {}
    for name, rec in data.items():
        groups.setdefault(rec.get("source", "kharita"), []).append(name)
    out = []
    for source, names in groups.items():
        title, licence = SOURCES.get(source, (source, ""))
        out.append(f"### {title}\n\n{f'Licence: {licence}.' if licence else ''}\n")
        out.append('<div class="kh-ramps">')
        for name in names:
            rec = data[name]
            colours = rec["colors"]
            if rec["kind"] == "categorical":
                fill = "".join(f'<i style="background:{c}"></i>' for c in colours)
                bar = f'<div class="kh-ramp-bar kh-steps">{fill}</div>'
            else:
                bar = (f'<div class="kh-ramp-bar" style="background:linear-gradient(to right,'
                       f'{",".join(colours)})"></div>')
            checks = check_ramp(name)
            badges = f'<span class="kh-badge">{rec["kind"]}</span>'
            if checks["colour_blind_safe"]:
                badges += '<span class="kh-badge kh-ok">colour-blind safe</span>'
            alias = f' <small>same as {rec["alias"]}</small>' if rec.get("alias") else ""
            out.append(f'<div class="kh-ramp"><code>ramp-{name}</code>{alias}{bar}'
                       f"<div>{badges}</div></div>")
        out.append("</div>\n")
    return "\n".join(out)


def api() -> str:
    """Every public function with its signature and full docstring."""
    out = []
    for name in sorted(kharita.__all__):
        obj = getattr(kharita, name)
        if not callable(obj) or inspect.isclass(obj):
            continue
        doc = inspect.cleandoc(obj.__doc__ or "")
        out.append(f"### `kh.{name}`\n\n```python\nkh.{name}{_signature(obj)}\n```\n\n"
                   f"{escape(doc)}\n")
    return "\n".join(out)


def basemaps(page: Path) -> str:
    """One preview per basemap, the same map on each."""
    out = ['<div class="kh-grid" markdown>']
    for name in BASEMAP_NAMES:
        eid = f"basemap-{name}"
        png = SITE / MAPS / f"{eid}.jpg"
        img = (f"![{name}]({_rel(page, f'{MAPS}/{eid}.jpg')}){{ loading=lazy }}" if png.exists()
               else '<div class="kh-missing">not drawn yet</div>')
        out.append(f'<div class="kh-card" markdown>\n{img}\n\n`basemap-{name}`\n</div>')
    out.append("</div>")
    return "\n".join(out)


def _fill(page: Path, kind: str, arg: str) -> str:
    if kind == "example":
        return example(page, arg)
    if kind == "ref":
        return ref(arg)
    if kind == "colors":
        return colors()
    if kind == "ramps":
        return ramps()
    if kind == "api":
        return api()
    if kind == "basemaps":
        return basemaps(page)
    if kind == "cheatsheet":
        # GRAMMAR.md is in the repository, not the site
        return cheatsheet().split("\n", 2)[2].replace(
            "](GRAMMAR.md)", "](https://github.com/MuniebA/kharita/blob/main/docs/GRAMMAR.md)")
    raise ValueError(f"{page}: unknown block kind '{kind}'")


def render(page: Path, text: str) -> str:
    """The page with every generated block filled."""
    return BLOCK.sub(lambda m: f"<!-- kh:{m.group(1)} {m.group(2)} -->\n"
                     f"{_fill(page, m.group(1), m.group(2).strip())}\n<!-- /kh -->", text)


def build() -> dict[Path, str]:
    """Every page that has generated blocks, rendered."""
    out = {}
    for page in sorted(SITE.rglob("*.md")):
        text = page.read_text(encoding="utf-8")
        if "<!-- kh:" in text:
            out[page] = render(page, text)
    return out


if __name__ == "__main__":
    changed = 0
    for page, text in build().items():
        if page.read_text(encoding="utf-8") != text:
            page.write_text(text, encoding="utf-8")
            changed += 1
    print(f"Updated {changed} pages")
