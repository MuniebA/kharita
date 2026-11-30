"""Draws every documentation example: a JPEG for the page and an HTML live map.

Run from the repository root, with internet, after the data notebooks have run:
    pip install -e ".[docs,terrain]" && playwright install chromium
    python tools/make_screenshots.py            # every example not drawn yet
    python tools/make_screenshots.py size halo  # only these, drawn again
    python tools/make_screenshots.py --redraw   # every example, drawn again
    python tools/make_screenshots.py --check    # build every map without a browser
Examples whose data is missing are skipped, and a page that will not load is retried once and
then skipped, both with a note. The pages are refreshed at the end, even after a failure.
"""

import ast
import os
import sys
import warnings
from difflib import get_close_matches
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from doc_examples import DATA, EXAMPLES  # noqa: E402

SITE = ROOT / "website"
VIEW = {"width": 1100, "height": 680}
# Seconds to let tiles, imagery and labels finish drawing
SETTLE = 9
# Seconds to wait for a live page and its map canvas
LOAD = 120


def load(names, ns: dict, failed: set) -> None:
    # Run each dataset's loading code once into the shared namespace
    for name in names:
        if name in ns["_loaded"] or name in failed:
            continue
        try:
            exec(DATA[name], ns)
            ns["_loaded"].add(name)
        except Exception as err:
            failed.add(name)
            print(f"  data '{name}' unavailable: {type(err).__name__}: {err}")


def run(code: str, ns: dict):
    """Run an example and return the value of its last expression, the map."""
    tree = ast.parse(code)
    last = tree.body.pop() if isinstance(tree.body[-1], ast.Expr) else None
    exec(compile(tree, "<example>", "exec"), ns)
    return eval(compile(ast.Expression(last.value), "<example>", "eval"), ns) if last else None


def draw(page, html: Path, jpg: Path) -> None:
    """Open a live map, wait for its canvas and tiles, save a JPEG."""
    page.goto(html.resolve().as_uri(), wait_until="domcontentloaded", timeout=LOAD * 1000)
    page.wait_for_selector("canvas", timeout=LOAD * 1000)
    page.wait_for_timeout(SETTLE * 1000)
    page.screenshot(path=str(jpg), type="jpeg", quality=85)


def main(argv: list[str]) -> int:
    import kharita as kh

    os.chdir(ROOT)
    warnings.filterwarnings("ignore")
    check = "--check" in argv
    named = [a for a in argv if not a.startswith("--")]
    redraw = "--redraw" in argv or bool(named)
    maps = SITE / "assets" / "maps"
    wanted = named or [e for e in EXAMPLES if redraw or not (maps / f"{e}.jpg").exists()
                       or not (SITE / "live" / f"{e}.html").exists()]
    ns = {"kh": kh, "_loaded": set()}
    failed: set = set()
    built = {}
    for eid in wanted:
        if eid not in EXAMPLES:
            close = ", ".join(get_close_matches(eid, EXAMPLES, n=3))
            print(f"skip {eid}: no such example" + (f" (did you mean {close}?)" if close else ""))
            continue
        data, code = EXAMPLES[eid]
        load([data], ns, failed)
        if data in failed:
            print(f"skip {eid}: needs '{data}'")
            continue
        m = run(code, ns)
        _ = m.lonboard
        built[eid] = m
        print(f"built {eid}")
    if check:
        return 0
    import make_site
    from playwright.sync_api import sync_playwright

    maps.mkdir(parents=True, exist_ok=True)
    (SITE / "live").mkdir(exist_ok=True)
    missed = []
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(args=["--ignore-gpu-blocklist",
                                              "--enable-unsafe-swiftshader"])
            for eid, m in built.items():
                html = SITE / "live" / f"{eid}.html"
                m.to_html(html)
                for attempt in (1, 2):
                    # A fresh page per try, so a stuck page cannot block the next one
                    page = browser.new_page(viewport=VIEW)
                    try:
                        draw(page, html, maps / f"{eid}.jpg")
                        print(f"drew {eid}")
                        break
                    except Exception as err:
                        print(f"  {eid} try {attempt}: {type(err).__name__}: "
                              f"{str(err).splitlines()[0]}")
                        if attempt == 2:
                            missed.append(eid)
                    finally:
                        page.close()
            browser.close()
    finally:
        for path, text in make_site.build().items():
            path.write_text(text, encoding="utf-8")
        print("pages refreshed")
    if missed:
        print(f"not drawn: {' '.join(missed)}. Run again to retry them.")
    return 1 if missed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))