"""The editable .pptx export: colours, notes and text boxes, without a browser."""

from __future__ import annotations

import sys
from pathlib import Path

from pptx import Presentation
from pptx.util import Emu

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import editable_pptx as ep  # noqa: E402


def test_a_translucent_colour_is_flattened_onto_the_ground():
    assert tuple(ep.rgb([0, 0, 0, 0.5], [200, 100, 50, 1])) == (100, 50, 25)
    assert ep.rgb(None, [0, 0, 0, 1]) is None


def test_each_talk_slide_gets_its_script_section_with_todays_figures():
    notes = ep.notes_for("makesense", 16)
    assert len(notes) == 16
    assert not any("{" in n for n in notes), "a figure was left unfilled"
    assert "6 of 8" in notes[2]


def _one_text_box(item: dict):
    prs = Presentation()
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    ep.add_text(slide, item, [255, 255, 255, 1])
    (shape,) = slide.shapes
    return shape


def _run(**kw) -> dict:
    return {"t": "x", "size": 20, "w": 400, "i": False, "c": [0, 0, 0, 1], "f": "sans"} | kw


def test_a_one_line_label_gets_room_to_spare_on_the_side_it_grows():
    # Google Slides wraps every box to its width, so a centred label widens both ways.
    box = _one_text_box(
        {"x": 100, "y": 10, "w": 100, "h": 20, "runs": [_run(t="Claude Code")], "align": "center", "one": True}
    )
    assert box.width == Emu(round(130 * ep.EMU)) and box.left == Emu(round(85 * ep.EMU))


def test_a_superscript_run_is_raised():
    box = _one_text_box(
        {"x": 0, "y": 0, "w": 50, "h": 20, "runs": [_run(t="Barea"), _run(t="1,2", sup=True)], "align": "left"}
    )
    runs = box.text_frame.paragraphs[0].runs
    assert runs[0]._r.get_or_add_rPr().get("baseline") is None
    assert runs[1]._r.get_or_add_rPr().get("baseline") == "30000"


def test_a_line_break_starts_a_new_paragraph():
    box = _one_text_box(
        {"x": 0, "y": 0, "w": 200, "h": 60, "runs": [_run(t="a", br=True), _run(t="b")], "align": "left", "lh": 30}
    )
    assert [p.text for p in box.text_frame.paragraphs] == ["a", "b"]


def test_an_in_deck_link_jumps_to_its_slide():
    prs = Presentation()
    first, target = (prs.slides.add_slide(prs.slide_layouts[6]) for _ in range(2))
    item = {"x": 0, "y": 0, "w": 200, "h": 20, "runs": [_run(t="Back", jump="faq")], "align": "left"}
    jumps: list = []
    ep.add_text(first, item, [255, 255, 255, 1], jumps)
    ((slide, run, to),) = jumps
    assert to == "faq"
    ep.link_to_slide(slide, run, target)
    click = run._r.get_or_add_rPr().find(ep.qn("a:hlinkClick"))
    assert click.get("action") == "ppaction://hlinksldjump"
    assert slide.part.related_part(click.get(ep.qn("r:id"))) is target.part
