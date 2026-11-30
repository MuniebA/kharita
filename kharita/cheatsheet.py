"""The one-page cheat sheet, written from the utility registry so it never falls out of date."""

import inspect

from kharita.basemaps import HOSTED, THEMES, basemap_names
from kharita.palette import ramp_names
from kharita.registry import BUILTIN_PRESETS, UTILITIES

# Sections in reading order; every utility must sit in one
GROUPS = {
    "Colour by data": ("fill", "stroke", "ramp", "scheme", "null"),
    "Size, lines and opacity": ("size", "width", "dash", "opacity", "highlight", "halo", "glow",
                                "mask"),
    "Labels, hover and legend": ("label", "tooltip", "legend"),
    "3D": ("extrude",),
    "Basemap": ("basemap", "theme", "relief", "buildings", "labels"),
    "Basemap elements": ("land", "water", "rivers", "parks", "roads", "streets", "borders",
                         "admin"),
    "Reuse": ("preset",),
}
INTRO = (
    "# kharita cheat sheet\n\n"
    "Generated from the registry by `python tools/make_cheatsheet.py`; do not edit by hand. "
    "Full rules in [GRAMMAR.md](GRAMMAR.md).\n\n"
    "A style is a space-separated list of utilities, in any order:\n\n"
    "```python\n"
    'kh.map(states, "fill-[pop/area] ramp-ylorrd scheme-q5 stroke-white", '
    'legend={"title": "People per km2"})\n'
    "```\n\n"
    "Colours are Tailwind shades (`teal-600`), `white`, `black`, `transparent` or hex in brackets "
    "(`[#0f766e]`), each with an optional `/opacity` (`teal-600/70`). Data goes in brackets: a "
    "column `[pop]`, a ratio `[pop/area]` or a column times a number `[pop*1000]`.\n"
)


def _cell(text: str) -> str:
    # Pipes inside a table cell would start a new column
    return text.replace("|", "\\|")


def _code(items) -> str:
    return ", ".join(f"`{_cell(x)}`" for x in items)


def _signature(fn) -> str:
    # Names and defaults only; type hints read differently across Python versions
    sig = inspect.signature(fn)
    params = [p.replace(annotation=inspect.Parameter.empty) for p in sig.parameters.values()]
    return str(sig.replace(parameters=params, return_annotation=inspect.Signature.empty))


def cheatsheet() -> str:
    """The cheat sheet as Markdown."""
    grouped = {name for names in GROUPS.values() for name in names}
    missing = sorted(set(UTILITIES) - grouped)
    if missing:
        raise ValueError(f"Utilities missing from the cheat sheet groups: {missing}")
    out = [INTRO]
    for title, names in GROUPS.items():
        out.append(f"## {title}\n\n| Utility | Does | Examples |\n| --- | --- | --- |")
        for name in names:
            u = UTILITIES[name]
            syntax = " ".join(f"`{_cell(part.strip())}`" for part in u.syntax.split(" | "))
            out.append(f"| {syntax} | {_cell(u.description)} | {_code(u.examples[:3])} |")
        out.append("")
    themes = [n for n in THEMES if n not in HOSTED]
    out.append("## Basemaps\n\n"
               f"Hosted: {_code(HOSTED)}. Themes kharita can recolour: {_code(themes)}. "
               f"All names: {_code(basemap_names())}.\n")
    out.append(f"## Ramps\n\n{len(ramp_names())} named ramps plus every Tailwind family "
               "(`ramp-teal`), two families (`ramp-teal-rose`) and your own stops "
               "(`ramp-[sky-100,indigo-500]`). Browse them with `kh.ramps()`.\n")
    out.append("## Presets\n\n| Preset | Expands to |\n| --- | --- |")
    out.extend(f"| `preset-{k}` | `{v}` |" for k, v in BUILTIN_PRESETS.items())
    out.append("\n## Functions\n\n| Function | Does |\n| --- | --- |")
    import kharita

    for name in sorted(kharita.__all__):
        obj = getattr(kharita, name)
        if callable(obj) and not inspect.isclass(obj):
            first = (obj.__doc__ or "").strip().splitlines()[0]
            out.append(f"| `kh.{name}{_cell(_signature(obj))}` | {_cell(first)} |")
    return "\n".join(out) + "\n"
