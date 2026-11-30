"""Phase 6d: card styles for titles and legends, positions, shapes, masks, example 2 designs."""

import pytest

import kharita as kh
from kharita import basemaps as kb
from kharita.cards import CardStyleError, parse_card
from kharita.legend import frame_card
from kharita.palette import get_ramp

# Card style strings


def test_card_words():
    c = parse_card("top-center bg-slate-900/80 text-white font-serif text-3xl font-bold italic "
                   "uppercase tracking-wide rounded-xl border shadow-none p-6 w-80 opacity-90 "
                   "text-center bg-blur")
    assert c.position == "tc" and c.bg == "rgba(15,23,42,0.800)" and c.color.startswith("rgba(255")
    assert c.size == 30 and c.weight == 700 and c.italic and c.uppercase and c.blur
    assert c.radius == 12 and c.padding == 24 and c.width == 320 and c.opacity == 0.9
    assert c.align == "center" and "Georgia" in c.family and c.shadow == "none"


def test_short_positions_and_outside():
    assert parse_card("br").position == "br"
    assert parse_card("below").position == "below"
    assert parse_card("middle-right").position == "mr"


def test_google_font_and_hex():
    c = parse_card("font-[Playfair_Display] bg-[#f1f4ce]/90 accent-[#e6745c]")
    assert c.google_font == "Playfair Display" and "Playfair Display" in c.family
    assert c.bg == "rgba(241,244,206,0.902)" and c.accent.startswith("rgba(230,116,92")


@pytest.mark.parametrize("bad, hint", [("bg-slat-900", "colour"), ("text-3xll", ""),
                                       ("rounded-xxl", "rounded-xl"), ("opacity-120", "0 to 100"),
                                       ("top-centre", "top-center")])
def test_bad_card_words_explain(bad, hint):
    with pytest.raises(CardStyleError, match=hint):
        parse_card(bad)


# Title card


def test_accent_words_and_kicker():
    html = frame_card("Street *types.*", kicker="Layer 08 . Streets",
                      card=parse_card("accent-rose-500 text-5xl font-[Instrument_Serif]"))
    assert '<span style="color:rgba(244,63,94,1.000)">types.</span>' in html
    assert "font-size:48px" in html and "Layer 08 . Streets" in html
    assert "fonts.googleapis.com/css2?family=Instrument+Serif" in html


def test_type_words_touch_only_the_title_line():
    html = frame_card("Coverage", subtitle="Median 0.45", source="BAG",
                      card=parse_card("uppercase italic"))
    title, rest = html.split("Coverage", 1)
    assert "text-transform:uppercase" in title and "uppercase" not in rest


def test_title_text_is_escaped():
    assert "&lt;b&gt;" in frame_card("<b>x</b>")


# Legend card


def test_row_legend_without_counts(polygons):
    m = kh.map(polygons, "fill-[region]", legend={"counts": False}, legend_style="below flex-row")
    html = m.legend_html()
    assert "flex-wrap:wrap" in html and "inline-flex" in html
    assert m.legend_position == "below"


def test_legend_style_beats_the_utility_position(polygons):
    m = kh.map(polygons, "fill-[pop] legend-tl", legend_style="bottom-center")
    assert m.legend_position == "bc"
    assert kh.map(polygons, "fill-[pop] legend-tc").legend_position == "tc"


def test_first_legend_style_wins(polygons):
    m = kh.Map().add(polygons, "fill-[pop]", legend_style="bg-black text-white")
    m.add(polygons.assign(geometry=polygons.representative_point()), "size-4",
          legend_style="bg-white")
    assert m.legend_card.bg.startswith("rgba(0,0,0")


# Placement in the notebook and the exported page


def test_title_and_legend_move_anywhere(polygons):
    m = kh.map(polygons, "fill-[pop]", title="T", title_style="top-center",
               legend_style="middle-right")
    panels = m._panels()
    assert set(panels) == {"tc", "mr"}
    css = m.widget().children[0].value
    assert "kh-overlay-tc{z-index:10" in css and "justify-self:center" in css


def test_above_and_below_add_rows(polygons):
    m = kh.map(polygons, "fill-[pop]", title="T", title_style="above",
               legend_style="below flex-row")
    css, grid = m.widget().children
    assert grid.layout.grid_template_rows == "auto 500px auto"
    assert "grid-area:2 / 1 / 3 / 2" in css.value and ".kh-below{grid-area:3" in css.value
    page = m.to_html()
    assert 'class="kh-outside kh-above"' in page and 'class="kh-outside kh-below"' in page
    view = '<script type="application/vnd.jupyter.widget-view+json">'
    assert f'<div class="kh-export-map">{view}' in page
    assert ".kh-export-map{height:72vh}" in page and "overflow:auto" in page


def test_export_wrapper_has_height(polygons):
    # The map fills its wrapper; a wrapper without a height draws a 0 px map
    assert ".kh-export-map{height:100vh}" in kh.map(polygons, "fill-[pop]").to_html()


def test_circle_shape_crops_and_credits(polygons):
    m = kh.map(polygons, "fill-[pop] theme-poster", shape="circle")
    css = m.widget().children[0].value
    assert "clip-path:circle(closest-side" in css and "#f1f4ce" in css
    assert "OpenStreetMap contributors" in m._panels()["br"]
    assert ".kh-export-map{clip-path:circle" in m.to_html()


def test_bad_shape():
    with pytest.raises(ValueError, match="circle"):
        kh.Map(shape="hexagon")


# Mask


def test_mask_cuts_the_site_out_of_the_world(polygons):
    layers = kh.layer(polygons.iloc[:1], "fill-transparent stroke-rose-400 mask-white/80")
    assert len(layers) == 2
    assert list(layers[0].get_fill_color) == [255, 255, 255, 204]


def test_mask_is_local_pieces_with_a_hole(polygons):
    # No world-sized polygon with a tiny hole: WebGL cannot triangulate it
    import shapely

    from kharita.adapter import _mask_pieces

    site = polygons.iloc[:1].geometry.values
    pieces = _mask_pieces(site)
    assert len(pieces) == 5 and len(pieces[0].interiors) >= 1
    inside = site[0].representative_point()
    assert not any(p.contains(inside) for p in pieces)
    assert shapely.union_all(pieces).union(site[0]).area == pytest.approx(360 * 170.1)


def test_mask_does_not_zoom_out_to_the_world(polygons):
    m = kh.Map()
    m.add(polygons, "fill-[pop]")
    m.add(polygons.iloc[:1], "fill-transparent mask-white/80")
    assert m.lonboard.view_state.zoom > 3


def test_mask_on_points_warns(points):
    with pytest.warns(kh.KharitaWarning, match="mask"):
        kh.layer(points, "mask-white/80")


# Example 2 themes and palettes


@pytest.mark.parametrize("name", ["silver", "charcoal", "ink", "poster"])
def test_new_themes_build(name):
    s = kb.style(name)
    assert s["layers"][0]["paint"]["background-color"] == kb.THEMES[name].background


def test_poster_buildings_mix_colours():
    paint = next(lyr for lyr in kb.style("poster")["layers"] if lyr["id"] == "buildings")["paint"]
    assert paint["fill-color"][0] == "match" and "#c4273c" in paint["fill-color"]


def test_theme_default_ramps(polygons):
    assert kh.map(polygons, "fill-[pop] theme-charcoal").bounds[0].fill_scale.colors[0] in \
        get_ramp("terracotta")["colors"] + ["#2a1517"]


@pytest.mark.parametrize("name, kind", [("skyline", "sequential"), ("pollen", "sequential"),
                                        ("coral", "sequential"), ("terracotta", "sequential"),
                                        ("lilac", "sequential"), ("blush", "sequential"),
                                        ("zoning", "categorical"), ("kiln", "categorical"),
                                        ("poster-warm", "categorical"),
                                        ("poster-lemon", "categorical"),
                                        ("poster-lagoon", "categorical")])
def test_example2_palettes(name, kind):
    assert get_ramp(name)["kind"] == kind
