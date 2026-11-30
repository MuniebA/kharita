"""MkDocs hooks for the kharita site, registered in mkdocs.yml."""

import re
from pathlib import Path

LIVE = re.compile(r'<a class="kh-live" href="([^"]+)">Open live map</a>')


def on_post_build(config, **kwargs):
    # Drop "Open live map" where the live page was not drawn, for example maps whose data
    # stays on the laptop, so the published site never links to a missing page
    site = Path(config["site_dir"])
    for page in site.rglob("*.html"):
        if "/live/" in page.as_posix():
            continue
        text = page.read_text(encoding="utf-8")
        if "kh-live" not in text:
            continue
        kept = LIVE.sub(lambda m, here=page.parent: m.group(0) if (here / m.group(1)).exists()
                        else "", text)
        if kept != text:
            page.write_text(kept, encoding="utf-8")
