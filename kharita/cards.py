"""Card style strings: how the title card and the legend look and where they sit.

A card style is a space-separated list of Tailwind-like words, for example
"top-center bg-slate-900/80 text-white font-serif text-3xl rounded-xl".
"""

import re
from dataclasses import dataclass, replace
from difflib import get_close_matches
from urllib.parse import quote_plus

from kharita.errors import CardStyleError
from kharita.palette import parse_color

# Every place a card can sit: inside the map, or above or below it
POSITIONS = {
    "top-left": "tl", "top-center": "tc", "top-right": "tr",
    "middle-left": "ml", "middle-right": "mr",
    "bottom-left": "bl", "bottom-center": "bc", "bottom-right": "br",
    "above": "above", "below": "below",
}
SHORT_POSITIONS = {v: v for v in POSITIONS.values()}
# Tailwind scales, in pixels
TEXT_SIZES = {"xs": 12, "sm": 14, "base": 16, "lg": 18, "xl": 20, "2xl": 24, "3xl": 30,
              "4xl": 36, "5xl": 48, "6xl": 60}
WEIGHTS = {"thin": 100, "extralight": 200, "light": 300, "normal": 400, "medium": 500,
           "semibold": 600, "bold": 700, "extrabold": 800, "black": 900}
RADII = {"none": 0, "sm": 2, "": 4, "md": 6, "lg": 8, "xl": 12, "2xl": 16, "3xl": 24, "full": 9999}
SHADOWS = {"none": "none", "sm": "0 1px 2px rgba(0,0,0,.08)", "": "0 1px 4px rgba(0,0,0,.14)",
           "md": "0 4px 10px rgba(0,0,0,.16)", "lg": "0 10px 24px rgba(0,0,0,.2)"}
TRACKING = {"tighter": "-0.05em", "tight": "-0.025em", "normal": "0", "wide": "0.025em",
            "wider": "0.05em", "widest": "0.1em"}
FAMILIES = {"sans": "system-ui,-apple-system,Segoe UI,Roboto,sans-serif",
            "serif": "ui-serif,Georgia,Cambria,Times New Roman,serif",
            "mono": "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"}
ALIGN = ("left", "center", "right")
WORDS = ("bg-<colour>", "bg-blur", "text-<colour>", "text-<size>", "text-left|center|right",
         "font-sans|serif|mono", "font-[Google Font]", "font-<weight>", "italic", "uppercase",
         "tracking-<size>", "rounded-<size>", "border", "border-<colour>", "shadow-<size>",
         "p-<n>", "w-<n>", "opacity-<n>", "accent-<colour>", "flex-row", *POSITIONS)


@dataclass(frozen=True)
class CardStyle:
    """How one card looks; None means the theme's default."""

    position: str | None = None
    bg: str | None = None
    blur: bool = False
    color: str | None = None
    size: int | None = None
    family: str | None = None
    google_font: str | None = None
    weight: int | None = None
    italic: bool = False
    uppercase: bool = False
    tracking: str | None = None
    align: str | None = None
    radius: int | None = None
    border: str | None = None
    shadow: str | None = None
    padding: int | None = None
    width: int | None = None
    opacity: float | None = None
    accent: str | None = None
    row: bool = False


def _css_colour(text: str, word: str) -> str:
    # A kharita colour as CSS rgba
    try:
        r, g, b, a = parse_color(text)
    except ValueError as err:
        raise CardStyleError(f"'{word}': {err}") from None
    return f"rgba({r},{g},{b},{a / 255:.3f})"


def _number(word: str, rest: str) -> int:
    if not rest.isdigit():
        raise CardStyleError(f"'{word}' needs a whole number, like {word.split('-')[0]}-4.")
    return int(rest)


def parse_card(text: str | None) -> CardStyle:
    """Read a card style string; raises CardStyleError with a suggestion on a bad word."""
    card = CardStyle()
    if not text:
        return card
    for word in re.findall(r"\S+\[[^\]]*\]\S*|\S+", text):
        card = _apply(card, word)
    return card


def _apply(card: CardStyle, word: str) -> CardStyle:
    # One word of a card style
    if word in POSITIONS or word in SHORT_POSITIONS:
        return replace(card, position=POSITIONS.get(word, word))
    if word == "italic":
        return replace(card, italic=True)
    if word == "uppercase":
        return replace(card, uppercase=True)
    if word == "flex-row":
        return replace(card, row=True)
    if word == "bg-blur":
        return replace(card, blur=True)
    if word == "border":
        return replace(card, border="1px solid rgba(0,0,0,.15)")
    if word in ("rounded", "shadow"):
        key = ""
        return replace(card, **({"radius": RADII[key]} if word == "rounded"
                                else {"shadow": SHADOWS[key]}))
    head, _, rest = word.partition("-")
    if head == "bg" and rest:
        return replace(card, bg=_css_colour(rest, word))
    if head == "text" and rest:
        if rest in TEXT_SIZES:
            return replace(card, size=TEXT_SIZES[rest])
        if rest in ALIGN:
            return replace(card, align=rest)
        return replace(card, color=_css_colour(rest, word))
    if head == "font" and rest:
        if rest in FAMILIES:
            return replace(card, family=FAMILIES[rest])
        if rest in WEIGHTS:
            return replace(card, weight=WEIGHTS[rest])
        if rest.startswith("[") and rest.endswith("]") and len(rest) > 2:
            name = rest[1:-1].replace("_", " ").strip()
            return replace(card, google_font=name,
                           family=f"'{name}',{FAMILIES['sans']}")
    if head == "tracking" and rest in TRACKING:
        return replace(card, tracking=TRACKING[rest])
    if head == "rounded" and rest in RADII:
        return replace(card, radius=RADII[rest])
    if head == "shadow" and rest in SHADOWS:
        return replace(card, shadow=SHADOWS[rest])
    if head == "border" and rest:
        if rest.isdigit():
            return replace(card, border=f"{int(rest)}px solid rgba(0,0,0,.15)")
        return replace(card, border=f"1px solid {_css_colour(rest, word)}")
    if head == "p" and rest:
        return replace(card, padding=_number(word, rest) * 4)
    if head == "w" and rest:
        return replace(card, width=_number(word, rest) * 4)
    if head == "opacity" and rest:
        value = _number(word, rest)
        if value > 100:
            raise CardStyleError(f"'{word}': opacity runs from 0 to 100.")
        return replace(card, opacity=value / 100)
    if head == "accent" and rest:
        return replace(card, accent=_css_colour(rest, word))
    known = [*POSITIONS, *(f"text-{k}" for k in TEXT_SIZES), *(f"font-{k}" for k in FAMILIES),
             *(f"font-{k}" for k in WEIGHTS), *(f"rounded-{k}" for k in RADII if k),
             *(f"shadow-{k}" for k in SHADOWS if k), *(f"tracking-{k}" for k in TRACKING),
             "italic", "uppercase", "flex-row", "bg-blur", "border"]
    close = get_close_matches(word, known, n=1)
    hint = f" Did you mean '{close[0]}'?" if close else ""
    raise CardStyleError(f"Unknown card style '{word}'.{hint} Card styles take "
                         f"{', '.join(WORDS[:-len(POSITIONS)])} and a position: "
                         f"{', '.join(POSITIONS)}.")


def font_link(card: CardStyle) -> str:
    """A Google Fonts stylesheet link for font-[Name], or an empty string."""
    if not card.google_font:
        return ""
    family = quote_plus(card.google_font)
    return (f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={family}'
            ':ital,wght@0,400;0,600;0,700;1,400&amp;display=swap">')


def type_css(card: CardStyle) -> str:
    """Inline CSS for the type words: italic, uppercase and letter spacing."""
    parts = []
    if card.italic:
        parts.append("font-style:italic")
    if card.uppercase:
        parts.append("text-transform:uppercase")
    if card.tracking:
        parts.append(f"letter-spacing:{card.tracking}")
    return ";".join(parts)


def box_css(card: CardStyle, bg: str, ink: str, line: str, padding: str, radius: int = 8,
            shadow: str | None = None, typography: bool = True) -> str:
    """Inline CSS for a card's outer box, with the theme's defaults where the card says nothing.

    typography=False leaves italic, uppercase and letter spacing to the caller, so a title card
    can apply them to the title line alone.
    """
    parts = [f"color:{card.color or ink}", f"background:{card.bg or bg}",
             f"padding:{f'{card.padding}px' if card.padding is not None else padding}",
             f"border-radius:{card.radius if card.radius is not None else radius}px",
             f"box-shadow:{card.shadow or shadow or f'0 1px 4px {line}'}"]
    if card.border:
        parts.append(f"border:{card.border}")
    if card.blur:
        parts.append("backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)")
    if card.width is not None:
        parts.append(f"width:{card.width}px;max-width:none")
    if card.opacity is not None:
        parts.append(f"opacity:{card.opacity}")
    if card.align:
        parts.append(f"text-align:{card.align}")
    if card.family:
        parts.append(f"font-family:{card.family}")
    if typography and (extra := type_css(card)):
        parts.append(extra)
    return ";".join(parts)
