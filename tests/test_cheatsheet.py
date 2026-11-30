"""The cheat sheet is generated from the registry and must match it."""

from pathlib import Path

from kharita.cheatsheet import cheatsheet
from kharita.registry import UTILITIES

SHEET = Path(__file__).resolve().parent.parent / "docs" / "CHEATSHEET.md"


def test_cheatsheet_is_current():
    # Fails after a registry change until tools/make_cheatsheet.py is run again
    assert SHEET.read_text(encoding="utf-8") == cheatsheet()


def test_every_utility_is_on_the_sheet():
    text = cheatsheet()
    for name in UTILITIES:
        assert f"`{name}" in text
