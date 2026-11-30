"""Writes docs/CHEATSHEET.md from the utility registry: python tools/make_cheatsheet.py"""

from pathlib import Path

from kharita.cheatsheet import cheatsheet

if __name__ == "__main__":
    path = Path(__file__).resolve().parent.parent / "docs" / "CHEATSHEET.md"
    path.write_text(cheatsheet(), encoding="utf-8")
    print(f"Wrote {path}")
