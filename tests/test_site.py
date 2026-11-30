"""The documentation site: generated blocks are current and every example is real."""

import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
if not (ROOT / "website").exists():
    # The source release ships the package and its tests, not the documentation site
    pytest.skip("documentation site not in this copy", allow_module_level=True)
sys.path.insert(0, str(ROOT / "tools"))

from doc_examples import EXAMPLES  # noqa: E402
from make_site import BLOCK, SITE, build  # noqa: E402

import kharita as kh  # noqa: E402


def test_generated_pages_are_current():
    # Fails after a change to a utility, ramp or example until tools/make_site.py runs again
    stale = [p.relative_to(SITE).as_posix() for p, text in build().items()
             if p.read_text(encoding="utf-8") != text]
    assert not stale, f"Run python tools/make_site.py; stale pages: {stale}"


def test_every_example_on_a_page_exists():
    used = set()
    for page in SITE.rglob("*.md"):
        for kind, arg in BLOCK.findall(page.read_text(encoding="utf-8")):
            if kind == "example":
                assert arg.strip() in EXAMPLES, f"{page.name}: {arg}"
                used.add(arg.strip())
    unused = {e for e in EXAMPLES if not e.startswith("basemap-")} - used
    assert not unused, f"examples not shown on any page: {sorted(unused)}"


@pytest.mark.parametrize("eid", sorted(EXAMPLES))
def test_example_styles_parse(eid):
    # Every style string in an example is valid, without loading its data
    code = EXAMPLES[eid][1]
    for style in re.findall(r'(?:kh\.map\([^,]+,|\.add\([^,]+,)\s*f?"([^"]+)"', code):
        kh.parse(re.sub(r"\{[^}]*\}", "100", style))


def test_every_page_is_in_the_nav():
    nav = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    pages = {p.relative_to(SITE).as_posix() for p in SITE.rglob("*.md")}
    missing = sorted(p for p in pages if p not in nav)
    assert not missing, f"Add to mkdocs.yml nav: {missing}"
