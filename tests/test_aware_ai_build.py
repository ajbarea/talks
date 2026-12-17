"""The AWARE-AI midpoint build: slide 4's development verdicts must match what the sphragis artifacts read."""

from __future__ import annotations

import importlib.util
import json
import pathlib

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
BUILD_PY = ROOT / "aware-ai-midpoint-2027" / "build.py"


def load_build():
    spec = importlib.util.spec_from_file_location("aware_build", BUILD_PY)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def write_pilots(results: pathlib.Path, verdicts: dict[str, str], **override) -> None:
    results.mkdir(parents=True)
    for org, verdict in verdicts.items():
        pilot = {
            "hypothesis": "H1",
            "window": "development",
            "exploratory": False,
            "metric": "logprob_per_token",
            "levels": [0.975, 0.95],
            "verdicts": {"0.975": verdict, "0.95": "supported"},
        } | override
        (results / f"partition-pilot-{org}-likelihood-chains.json").write_text(json.dumps(pilot))


@pytest.fixture
def build(tmp_path, monkeypatch):
    monkeypatch.setenv("SPHRAGIS", str(tmp_path / "sphragis"))
    return load_build()


def test_dev_verdicts_pass_when_the_artifacts_read_as_the_slide_says(build, tmp_path):
    write_pilots(tmp_path / "sphragis" / "datasets" / "results", build.DEV_CLAIM)
    assert build.dev_verdicts() == build.DEV_CLAIM


def test_dev_verdicts_fail_when_an_organization_reads_otherwise(build, tmp_path):
    changed = build.DEV_CLAIM | {"qt": "inconclusive"}
    write_pilots(tmp_path / "sphragis" / "datasets" / "results", changed)
    with pytest.raises(SystemExit, match="reword slide 4"):
        build.dev_verdicts()


@pytest.mark.parametrize(
    "field",
    [{"hypothesis": "H2"}, {"window": "test"}, {"exploratory": True}, {"metric": "exact_match"}],
    ids=lambda f: next(iter(f)),
)
def test_dev_verdicts_refuse_a_pilot_that_is_not_the_registered_development_reading(build, tmp_path, field):
    write_pilots(tmp_path / "sphragis" / "datasets" / "results", build.DEV_CLAIM, **field)
    with pytest.raises(SystemExit, match="not H1's registered development reading"):
        build.dev_verdicts()


def test_every_claimed_verdict_has_slide_text(build):
    assert set(build.DEV_CLAIM.values()) <= set(build.VERDICT_TEXT)
    assert set(build.DEV_CLAIM) == set(build.DEV_NAMES)


def test_slide_4_words_name_exactly_the_organizations_the_claim_marks_supported(build):
    # The dots come from DEV_CLAIM; the title, notes and script are typed, so they must follow it.
    won = [build.DEV_NAMES[org] for org, verdict in build.DEV_CLAIM.items() if verdict == "supported"]
    lost = [build.DEV_NAMES[org] for org, verdict in build.DEV_CLAIM.items() if verdict != "supported"]
    heading, _, notes = build.SLIDES[3]
    script = dict(build.script_sections(build.SCRIPT.read_text()))[heading]
    phrase = " and ".join(won)
    assert heading.endswith(f"at {phrase}")
    assert all(name not in heading for name in lost)
    assert any(f"wins at {phrase}" in note for note in notes)
    assert f"wins at {phrase}" in script


def test_slide_4_words_call_a_bounded_lead_negligible(build):
    # The other side of the claim: each organization whose lead is bounded below the smallest effect
    # that matters is named as such in the notes and the script, and no other is.
    heading, _, notes = build.SLIDES[3]
    script = dict(build.script_sections(build.SCRIPT.read_text()))[heading]
    for org, verdict in build.DEV_CLAIM.items():
        name = build.DEV_NAMES[org]
        bounded = verdict == "bounded"
        assert any(f"any {name} lead is negligible" in note for note in notes) == bounded
        assert (f"at {name}, any lead is smaller than the smallest effect that matters" in script) == bounded


def sizes(shape) -> list[float]:
    return [r.font.size.pt for p in shape.text_frame.paragraphs for r in p.runs if r.font.size]


def test_title_slide_sets_the_talk_title_in_its_title_placeholder_larger_than_any_other_text(build):
    from pptx import Presentation

    prs = Presentation()
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    build.name_slide(slide)
    heading = slide.shapes.title
    assert " ".join(heading.text_frame.text.split()) == " ".join(build.TALK)
    others = [pt for s in slide.shapes if s.has_text_frame and s.shape_id != heading.shape_id for pt in sizes(s)]
    assert others and max(sizes(heading)) > max(others)


def test_problem_slide_carries_no_caption_line(build):
    from pptx import Presentation

    prs = Presentation()
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    build.problem(slide)
    texts = [s.text_frame.text for s in slide.shapes if s.has_text_frame and s.text_frame.text.strip()]
    assert not [t for t in texts if "illustrative" in t.lower()]


def cohort(slot_title: str, *extra: str):
    """A cohort-like deck: another trainee's slide, then AJ's slot with any extra text boxes on it."""
    from pptx import Presentation
    from pptx.util import Inches

    prs = Presentation()
    other = prs.slides.add_slide(prs.slide_layouts[5])
    other.shapes.title.text_frame.text = "Another trainee"
    slot = prs.slides.add_slide(prs.slide_layouts[5])
    slot.shapes.title.text_frame.text = slot_title
    for text in extra:
        slot.shapes.add_textbox(Inches(1), Inches(4), Inches(3), Inches(0.5)).text_frame.text = text
    return prs


def rebuilt(build, prs):
    """Take the slot and redraw the title slide, as build() does, then reload the saved deck."""
    import io

    from pptx import Presentation

    build.name_slide(build.take_slot(prs, "template"))
    buf = io.BytesIO()
    prs.save(buf)
    return Presentation(buf)


def texts(prs) -> list[str]:
    return sorted(s.text_frame.text for s in prs.slides[0].shapes if s.has_text_frame and s.text_frame.text)


def test_take_slot_keeps_the_organizers_shapes_across_rebuilds(build):
    first = rebuilt(build, cohort(f" {build.NAME} ", "Organizer note"))
    assert len(first.slides) == 1 and "Organizer note" in texts(first)
    assert " ".join(first.slides[0].shapes.title.text_frame.text.split()) == " ".join(build.TALK)
    again = rebuilt(build, first)
    assert texts(again) == texts(first)
    assert len(list(again.slides[0].shapes)) == len(list(first.slides[0].shapes)) == 4


def test_take_slot_clears_an_older_builds_presenter_box(build):
    old = f"An older title\nPhD student\n{build.ADVISOR}"
    prs = rebuilt(build, cohort(build.NAME, old, "Organizer note"))
    assert old not in texts(prs) and "Organizer note" in texts(prs)
    assert sum(build.ADVISOR in t for t in texts(prs)) == 1


def test_take_slot_finds_a_past_build_after_a_retitle(build):
    prs = rebuilt(build, cohort(build.NAME))
    prs.slides[0].shapes.title.text_frame.text = "A retitled talk"
    assert build.take_slot(prs, "template").shapes.title.text_frame.text == "A retitled talk"


def test_take_slot_names_both_marks_when_no_slot_is_found(build):
    with pytest.raises(SystemExit, match="advisor"):
        build.take_slot(cohort("Someone else"), "template")


def test_take_slot_finds_the_rule_after_google_slides_renames_it(build):
    prs = rebuilt(build, cohort(build.NAME))
    for n, shp in enumerate(prs.slides[0].shapes):
        shp.name = f"Google Shape;{90 + n};p1"
    again = rebuilt(build, prs)
    assert len(list(again.slides[0].shapes)) == 3


def test_take_slot_refuses_two_slots_and_says_which(build):
    prs = cohort(build.NAME)
    prs.slides[0].shapes.title.text_frame.text = build.NAME
    with pytest.raises(SystemExit, match=r"found 2: slides \[1, 2\]"):
        build.take_slot(prs, "template")


def test_take_slot_ignores_another_trainee_with_the_same_advisor(build):
    prs = cohort(build.NAME)
    from pptx.util import Inches

    box = prs.slides[0].shapes.add_textbox(Inches(1), Inches(4), Inches(6), Inches(1))
    box.text_frame.text = f"Another Trainee\n{build.ADVISOR}"
    slot = build.take_slot(prs, "template")
    assert slot.shapes.title.text_frame.text == build.NAME


def bar(slide, width=1.5, height=0.05, rgb="0B3A66", text="", scheme=False, outline=False, line=False):
    """A filled bar, a look-alike of the title slide's rule unless a parameter differs."""
    from pptx.dml.color import RGBColor
    from pptx.enum.dml import MSO_THEME_COLOR
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.util import Inches

    if line:  # a connector: no fill at all
        from pptx.enum.shapes import MSO_CONNECTOR

        c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(1), Inches(5), Inches(1 + width), Inches(5))
        c.line.color.rgb = RGBColor.from_string(rgb)
        return c
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1), Inches(5), Inches(width), Inches(height))
    s.name = "Google Shape;99;p1"
    if outline:  # no fill, a navy outline
        s.fill.background()
        s.line.color.rgb = RGBColor.from_string(rgb)
        return s
    s.fill.solid()
    if scheme:
        s.fill.fore_color.theme_color = MSO_THEME_COLOR.ACCENT_1
    else:
        s.fill.fore_color.rgb = RGBColor.from_string(rgb)
    if text:
        s.text_frame.text = text
    return s


@pytest.mark.parametrize(
    "kw",
    [
        {"width": 9},
        {"height": 0.3},
        {"rgb": "888888"},
        {"text": "Note"},
        {"scheme": True},
        {"outline": True},
        {"line": True},
    ],
    ids=["wide", "thick", "grey", "with-text", "theme-colour", "outline-only", "connector"],
)
def test_take_slot_keeps_a_look_alike_of_the_rule_on_a_past_build(build, kw):
    prs = rebuilt(build, cohort(build.NAME))
    bar(prs.slides[0], **kw)
    again = rebuilt(build, prs)
    assert len(list(again.slides[0].shapes)) == 4  # title, rule, presenter box, the look-alike


def test_take_slot_keeps_a_rule_like_bar_on_an_untouched_cohort_slot(build):
    prs = cohort(build.NAME)
    bar(prs.slides[1])
    slot = build.take_slot(prs, "template")
    assert len(list(slot.shapes)) == 2  # title placeholder and the organizers' bar


def test_take_slot_finds_the_rule_by_name_whatever_it_looks_like(build):
    prs = rebuilt(build, cohort(build.NAME))
    rule = next(s for s in prs.slides[0].shapes if s.name == build.RULE)
    rule.width = rule.width * 2
    assert len(list(rebuilt(build, prs).slides[0].shapes)) == 3


def test_take_slot_needs_name_and_advisor_in_one_box(build):
    from pptx.util import Inches

    prs = cohort("Another trainee's talk")
    slide = prs.slides[1]
    slide.shapes.add_textbox(Inches(1), Inches(4), Inches(3), Inches(0.5)).text_frame.text = build.NAME
    slide.shapes.add_textbox(Inches(1), Inches(5), Inches(3), Inches(0.5)).text_frame.text = build.ADVISOR
    with pytest.raises(SystemExit, match="found 0"):
        build.take_slot(prs, "template")


def test_take_slot_keeps_a_placeholder_that_holds_the_advisor_line(build):
    from pptx import Presentation

    prs = Presentation()
    slot = prs.slides.add_slide(prs.slide_layouts[1])  # title and body placeholders
    slot.shapes.title.text_frame.text = build.NAME
    slot.placeholders[1].text_frame.text = build.ADVISOR
    assert len(list(build.take_slot(prs, "template").shapes)) == 2
