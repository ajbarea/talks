# /// script
# requires-python = ">=3.12"
# dependencies = ["python-pptx==1.0.2"]
# ///
"""AJ's slides for the AWARE-AI Winter Symposium midpoint talks, built on the shared deck's own template.

The symposium deck is one Google Slides file for the whole cohort. Export it as .pptx (File > Download >
Microsoft PowerPoint) and pass it as TEMPLATE: this keeps AJ's name slide, drops every other slide, and adds
his talk slides on the deck's own layouts, so they import with its look. Figures are native shapes, so they
stay editable in Google Slides. Every number comes from the Federated Agents talk's generated readings, and
the development verdicts on slide 4 from the sphragis artifacts (SPHRAGIS, default a sibling checkout).

    uv run aware-ai-midpoint-2027/build.py TEMPLATE.pptx OUT_DIR

Writes OUT_DIR/aware-ai-midpoint-2027.pptx and OUT_DIR/script.md (the script with its figures filled in),
and fails when the script's sections do not match the slides, the script runs past the time budget, or the
artifacts no longer read the way slide 4 says.
"""

from __future__ import annotations

import datetime as dt
import importlib.util
import json
import pathlib
import re
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_COLOR_TYPE, MSO_FILL, MSO_LINE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE, MSO_SHAPE_TYPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.opc.packuri import PackURI
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

HERE = pathlib.Path(__file__).resolve().parent
FIGURES = HERE.parent / "federated-agents" / "figures.py"
READINGS = HERE.parent / "federated-agents" / "data" / "readings.js"
SCRIPT = HERE / "script.md"
NAME = "AJ Barea"  # the title of AJ's slot in the cohort template
TALK = (  # title, subtitle
    "Learning an Organization's House Style Without Giving It Away",
    "Federated Coding Agents with Declared Boundaries",
)
TALK_TITLE = ": ".join(TALK)
ADVISOR = "AWARE-AI advisor: Dr. Reynold Bailey"  # on the title slide; also marks a past build's title slide
RULE = "presenter rule"  # the name of the title slide's rule, so a rebuild can find and redraw it
RULE_W = 1.5  # its width in inches: with its colour, how a rebuild knows it once Google Slides renames it
WPM = 140  # a presenter's pace, words a minute
BUDGET_MIN = 4.5  # the organizers cut at 5:00; this leaves headroom
TALK_DAY = dt.date(2027, 1, 12)  # the "Today" mark on slide 6

# Type sizes in points on the 10 in wide canvas (24 pt here is 32 pt on a 13.33 in slide). Body text
# stays at 18 pt or more for a projector and a Zoom window; only the footnotes drop to 16.
TITLE_PT = 28
BODY_PT = 20
LABEL_PT = 18
FOOT_PT = 16
# The title slide: the talk's title is the largest text on it, the presenter's lines step down beneath.
COVER_PT = (40, 26)  # title, subtitle
PRESENTER_PT = 22

# Colours. The deck's own text is black Arial on white; the one accent is the Federated Agents deck's
# label navy (federated-agents/deck.css --label), so the slides read as the same research.
INK = RGBColor(0x00, 0x00, 0x00)
MUTED = RGBColor(0x59, 0x59, 0x59)  # the template's dk2, 7:1 on white
ACCENT = RGBColor(0x0B, 0x3A, 0x66)
TINT = RGBColor(0xDB, 0xE7, 0xF1)  # federated-agents/deck.css --band
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
CODE_FONT = "Courier New"

#: Slide 4's claim: H1's development reading per organization at the primary level, as the RPA
#: one-pager states it (own beats sibling at OpenStack and Qt; Wikimedia's lead is bounded below the
#: smallest effect that matters). The build fails when the artifacts read otherwise.
DEV_CLAIM = {"openstack": "supported", "qt": "supported", "wikimedia": "bounded"}
DEV_NAMES = {"openstack": "OpenStack", "qt": "Qt", "wikimedia": "Wikimedia"}
VERDICT_TEXT = {"supported": "Yes; how much is still open", "bounded": "Any lead is negligible"}


def figures_module():
    """The Federated Agents talk's figures.py, which reads the sphragis artifacts (SPHRAGIS)."""
    spec = importlib.util.spec_from_file_location("fa_figures", FIGURES)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def readings() -> dict:
    text = READINGS.read_text()
    start = text.index("{", text.index("readings:"))
    return json.JSONDecoder().raw_decode(text, start)[0]


def dev_verdicts() -> dict[str, str]:
    """H1's development verdict per organization, at the first (primary) of the pilot's levels."""
    fig = figures_module()
    found = {}
    for org in DEV_CLAIM:
        pilot = fig.load(f"partition-pilot-{org}-likelihood-chains.json")
        if (
            pilot["hypothesis"] != "H1"
            or pilot["window"] != "development"
            or pilot["exploratory"]
            or pilot["metric"] != fig.METRIC
        ):
            raise SystemExit(f"{org}'s pilot is not H1's registered development reading")
        found[org] = pilot["verdicts"][str(pilot["levels"][0])]
    if found != DEV_CLAIM:
        raise SystemExit(f"slide 4 says {DEV_CLAIM}, the artifacts read {found}: reword slide 4 and its script")
    return found


def fill(text: str, r: dict) -> str:
    def one(m: re.Match) -> str:
        if m.group(1) not in r:
            raise SystemExit(f"script names readings.{m.group(1)}, which {READINGS.name} lacks")
        return str(r[m.group(1)])

    return re.sub(r"\{readings\.([a-z_]+)\}", one, text)


# Drawing helpers, in inches on the 10 x 5.625 in canvas.


def text_box(slide, x, y, w, h, runs, size=BODY_PT, color=INK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, font=None):
    """A text box; `runs` is a string, or a list of paragraphs, each a list of (text, bold, colour) runs."""
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    write(box.text_frame, runs, size, color, align, anchor, font)
    return box


def write(tf, runs, size, color, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, font=None):
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.vertical_anchor = anchor
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, side, Inches(0.06))
    paras = [[(runs, False, color)]] if isinstance(runs, str) else runs
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        for text, bold, colour, *rest in para:
            run = p.add_run()
            run.text = text
            run.font.size = Pt(rest[0] if rest else size)
            run.font.bold = bold
            run.font.color.rgb = colour
            if font:
                run.font.name = font


def shape(slide, kind, x, y, w, h, fill=None, line=None, weight=1.25, dash=False):
    s = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    s.shadow.inherit = False
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(weight)
        if dash:
            s.line.dash_style = MSO_LINE.DASH
    return s


def label(s, runs, size=BODY_PT, color=INK, align=PP_ALIGN.CENTER, font=None):
    write(s.text_frame, runs, size, color, align, MSO_ANCHOR.MIDDLE, font)


def arrow(slide, x1, y1, x2, y2, color=ACCENT, weight=2):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = color
    c.line.width = Pt(weight)
    ln = c.line._get_or_add_ln()
    tail = ln.makeelement(qn("a:tailEnd"), {"type": "triangle", "w": "med", "len": "med"})
    ln.append(tail)
    return c


def title(slide, text):
    t = slide.shapes.title
    t.left, t.top, t.width, t.height = Inches(0.34), Inches(0.2), Inches(9.32), Inches(1.05)
    write(t.text_frame, text, TITLE_PT, INK, anchor=MSO_ANCHOR.TOP)


def notes(slide, bullets):
    slide.notes_slide.notes_text_frame.text = "\n".join(f"- {b}" for b in bullets)


# The slides. Each body runs from under its title (about 1.3 in) to the foot (about 5.4 in), so no slide
# leaves an empty band at the bottom.


def name_slide(slide):
    """The talk's title in the slide's title placeholder, largest, over a rule and the presenter's lines.

    The ink spans about 1.25 to 4.5 in of the 5.625 in height, so neither band above nor below it passes a
    quarter of the slide. The title box is bottom-anchored and tall enough for a third line, should another
    renderer wrap the first. The title placeholder is what the outline, a screen reader and a PDF export read
    as the slide's heading, so the talk's title goes there, not the name.
    """
    t = slide.shapes.title
    t.left, t.top, t.width, t.height = Inches(0.3), Inches(0.45), Inches(9.4), Inches(2.5)
    t.text_frame.clear()  # the slot's own text: AJ's name in the cohort deck
    write(
        t.text_frame,
        [[(TALK[0], True, INK, COVER_PT[0])], [(TALK[1], False, ACCENT, COVER_PT[1])]],
        COVER_PT[0],
        INK,
        PP_ALIGN.CENTER,
        MSO_ANCHOR.BOTTOM,
    )
    shape(slide, MSO_SHAPE.RECTANGLE, 5 - RULE_W / 2, 3.22, RULE_W, 0.05, fill=ACCENT).name = RULE
    text_box(
        slide,
        0.5,
        3.47,
        9.0,
        1.3,
        [
            [(NAME, True, INK, PRESENTER_PT)],
            [("PhD student, Computing and Information Sciences · AI Software track", False, MUTED)],
            [(ADVISOR, False, MUTED)],
        ],
        size=LABEL_PT,
        align=PP_ALIGN.CENTER,
    )


def problem(slide):
    for x, head in ((0.4, "An AI assistant writes"), (3.575, "A reviewer replies"), (6.75, "The fix the team wants")):
        text_box(slide, x, 1.4, 2.85, 0.42, head, LABEL_PT, MUTED, PP_ALIGN.CENTER)
    a = shape(slide, MSO_SHAPE.RECTANGLE, 0.4, 1.85, 2.85, 1.15, fill=TINT)
    label(a, "db = connect(URL)", LABEL_PT, font=CODE_FONT)
    b = shape(slide, MSO_SHAPE.ROUNDED_RECTANGULAR_CALLOUT, 3.575, 1.85, 2.85, 1.15, fill=WHITE, line=ACCENT, weight=2)
    label(b, "Please use our team_db() helper here.", LABEL_PT)
    c = shape(slide, MSO_SHAPE.RECTANGLE, 6.75, 1.85, 2.85, 1.15, fill=TINT, line=ACCENT, weight=2)
    label(c, "db = team_db()", LABEL_PT, font=CODE_FONT)
    arrow(slide, 3.27, 2.42, 3.55, 2.42)
    arrow(slide, 6.445, 2.42, 6.725, 2.42)
    rows = (
        ("House rules like this live in code review, ", "one comment at a time, rarely written down."),
        (
            "Pooling what organizations share could help all, ",
            "but pooled training can reveal each one's private practice.",
        ),
    )
    for y, (plain, strong) in zip((3.45, 4.35), rows, strict=True):
        shape(slide, MSO_SHAPE.RECTANGLE, 0.4, y + 0.08, 0.08, 0.6, fill=ACCENT)
        text_box(slide, 0.6, y, 9.0, 0.78, [[(plain, False, INK), (strong, True, ACCENT)]], BODY_PT)


def idea(slide):
    org = shape(slide, MSO_SHAPE.RECTANGLE, 0.4, 1.4, 3.3, 2.65, line=ACCENT, weight=1.25)
    org.text_frame.text = ""
    text_box(slide, 0.45, 1.43, 3.2, 0.42, [[("One organization's repos", True, INK)]], LABEL_PT)
    repos = (("Shared", "the docs repo"), ("Shared", "a client library"), ("Private", "billing service"))
    for i, (tag, what) in enumerate(repos):
        y = 1.95 + i * 0.68
        shared = tag == "Shared"
        row = shape(slide, MSO_SHAPE.RECTANGLE, 0.55, y, 3.0, 0.55, fill=TINT if shared else WHITE, line=ACCENT)
        label(row, [[(f"{tag}: ", True, ACCENT), (what, False, INK)]], LABEL_PT, align=PP_ALIGN.LEFT)
    model = shape(slide, MSO_SHAPE.RECTANGLE, 3.95, 1.75, 2.55, 2.32, fill=TINT)
    model.text_frame.text = ""
    shared_box = shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, 4.05, 1.9, 2.35, 0.62, fill=ACCENT)
    label(shared_box, [[("Shared add-on", True, WHITE)]], BODY_PT)
    private_box = shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, 4.05, 2.95, 2.35, 0.62, fill=WHITE, line=ACCENT, weight=2)
    label(private_box, [[("Private add-on", True, ACCENT)]], BODY_PT)
    text_box(slide, 3.95, 3.62, 2.55, 0.42, "Frozen open model", LABEL_PT, align=PP_ALIGN.CENTER)
    arrow(slide, 3.57, 2.22, 4.03, 2.16)
    arrow(slide, 3.57, 2.9, 4.03, 2.3)
    arrow(slide, 3.57, 3.58, 4.03, 3.3)
    server = shape(slide, MSO_SHAPE.RECTANGLE, 7.0, 1.6, 2.6, 1.0, fill=WHITE, line=MUTED, weight=1.5)
    label(server, "Server combines shared updates from every organization", LABEL_PT)
    arrow(slide, 6.43, 2.1, 6.97, 2.1)
    arrow(slide, 6.97, 2.32, 6.43, 2.32)
    inside = shape(slide, MSO_SHAPE.RECTANGLE, 7.0, 2.85, 2.6, 0.85, fill=WHITE, line=MUTED, weight=1.5, dash=True)
    label(inside, "Never leaves the organization", LABEL_PT, MUTED)
    shape(slide, MSO_SHAPE.RECTANGLE, 6.43, 3.25, 0.54, 0.03, fill=MUTED)
    questions = (
        ("1. Where does house style live?", "Project or organization?"),
        ("2. Does sharing pay?", "Gain beyond own data"),
        ("3. Does the boundary hold?", "What sharing gives away"),
    )
    for i, (q, sub) in enumerate(questions):
        now = i == 0
        card = shape(slide, MSO_SHAPE.RECTANGLE, 0.4 + i * 3.1, 4.3, 2.95, 1.0, fill=ACCENT if now else TINT)
        label(
            card,
            [[(q, True, WHITE if now else ACCENT)], [(sub, False, WHITE if now else INK, FOOT_PT)]],
            LABEL_PT,
        )


def evidence(slide, r):
    for x, half, addon in ((0.4, "Half A of projects", "Own add-on"), (2.6, "Half B of projects", "Sibling add-on")):
        label(shape(slide, MSO_SHAPE.RECTANGLE, x, 1.45, 2.0, 0.65, fill=TINT), half, LABEL_PT)
        chip = shape(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, 2.4, 2.0, 0.6, fill=ACCENT)
        label(chip, [[(addon, True, WHITE)]], LABEL_PT)
        arrow(slide, x + 1.0, 2.12, x + 1.0, 2.37)
        arrow(slide, x + 1.0, 3.02, x + 1.0, 3.27)
    target = shape(slide, MSO_SHAPE.RECTANGLE, 0.4, 3.3, 4.2, 0.85, fill=WHITE, line=ACCENT, weight=2)
    label(
        target,
        [[("Unseen reviews from half A", True, INK)], [("Which better predicts the real fix?", False, MUTED, FOOT_PT)]],
        LABEL_PT,
    )
    text_box(slide, 5.0, 1.4, 4.6, 0.45, [[("Does the own add-on win?", True, ACCENT)]], BODY_PT)
    verdicts = dev_verdicts()
    for i, org in enumerate(("openstack", "qt", "wikimedia")):
        y = 1.98 + i * 0.73
        win = verdicts[org] == "supported"
        shape(slide, MSO_SHAPE.OVAL, 5.07, y + 0.15, 0.3, 0.3, fill=ACCENT if win else None, line=ACCENT, weight=2)
        text_box(slide, 5.5, y, 1.75, 0.6, [[(DEV_NAMES[org], True, INK)]], BODY_PT, anchor=MSO_ANCHOR.MIDDLE)
        text_box(slide, 7.25, y, 2.35, 0.6, VERDICT_TEXT[verdicts[org]], LABEL_PT, anchor=MSO_ANCHOR.MIDDLE)
    runs, found = r["planted_runs"], r["planted_found"]
    text_box(
        slide,
        0.4,
        4.27,
        4.4,
        0.65,
        [[("Planted fake rules, ", True, ACCENT), (f"as a check: found in {found} of {runs} splits", False, INK)]],
        LABEL_PT,
    )
    per_row, d, gap = 15, 0.22, 0.083
    for i in range(runs):
        x = 5.07 + (i % per_row) * (d + gap)
        y = 4.33 + (i // per_row) * (d + gap)
        shape(slide, MSO_SHAPE.OVAL, x, y, d, d, fill=ACCENT if i < found else None, line=ACCENT, weight=1.5)
    text_box(
        slide,
        0.4,
        5.0,
        9.2,
        0.45,
        f"Development months only ({r['window_dev']}). The sealed test months decide.",
        FOOT_PT,
        MUTED,
    )


def beyond(slide):
    columns = (
        (
            0.45,
            "AWARE-AI",
            (
                "BONSAI lab rotation: 4 pull requests to lab code",
                "Hackathons: Best AI Model (spring), Best Presentation (fall)",
                "Talk to the AI Software track on makesense (Sept)",
            ),
        ),
        (
            5.1,
            "Dissemination",
            (
                "IAAI-27: makesense accepted as an oral (Montréal, Feb 2027)",
                "SCADS 2026 Technical Report: two chapters",
                "Co-author: IEEE Intelligent Systems; IJCNN 2026",
                "Talks: Rochester Security Summit, LDQIS lab, CISC-810",
            ),
        ),
    )
    top, bottom = 1.95, 5.35
    for x, head, items in columns:
        pitch = (bottom - top) / len(items)
        text_box(slide, x, 1.35, 4.4, 0.5, [[(head, True, ACCENT)]], 22)
        shape(slide, MSO_SHAPE.RECTANGLE, x + 0.06, 1.85, 4.3, 0.03, fill=ACCENT)
        for i, item in enumerate(items):
            y = top + i * pitch
            shape(slide, MSO_SHAPE.OVAL, x + 0.05, y + 0.17, 0.17, 0.17, fill=ACCENT)
            text_box(slide, x + 0.3, y, 4.15, pitch - 0.05, item, BODY_PT)


def timeline(slide):
    # Dated marks sit on one scale (Dec 3 at x = 1.0, Feb 1 at x = 4.25), so the gaps read true. A filled
    # dot is a date on or before TALK_DAY; a hollow one is still ahead.
    def at(day: dt.date) -> float:
        return 1.0 + (day - dt.date(2026, 12, 3)).days / 60 * 3.25

    dated = (
        (dt.date(2026, 12, 3), "Dec 3", ["Test registered", "on OSF"]),
        (dt.date(2027, 2, 1), "Feb 1", ["Sealed test", "months open"]),
        (dt.date(2027, 3, 10), "Mar 10", ["Question 1 paper", "to ASE 2027"]),
    )
    events = [(at(day), date, what, day <= TALK_DAY) for day, date, what in dated]
    events.append((8.55, "Then", ["Questions 2", "and 3"], False))
    line_y = 2.25
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(0.45), Inches(line_y), Inches(9.55), Inches(line_y))
    c.line.color.rgb = ACCENT
    c.line.width = Pt(2.5)
    for x, date, what, past in events:
        text_box(slide, x - 0.85, 1.6, 1.7, 0.48, [[(date, True, ACCENT)]], BODY_PT, align=PP_ALIGN.CENTER)
        shape(
            slide,
            MSO_SHAPE.OVAL,
            x - 0.14,
            line_y - 0.14,
            0.28,
            0.28,
            fill=ACCENT if past else WHITE,
            line=ACCENT,
            weight=2.25,
        )
        half = min(1.05, x - 0.05)  # centred on its dot, kept on the slide
        text_box(
            slide,
            x - half,
            2.5,
            2 * half,
            0.95,
            [[(line, False, INK)] for line in what],
            LABEL_PT,
            align=PP_ALIGN.CENTER,
        )
    today = at(TALK_DAY)
    t = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(today), Inches(2.05), Inches(today), Inches(2.85))
    t.line.color.rgb = INK
    t.line.width = Pt(1.5)
    t.line.dash_style = MSO_LINE.DASH
    text_box(slide, today - 0.5, 1.6, 1.0, 0.48, [[("Today", True, INK)]], BODY_PT, align=PP_ALIGN.CENTER)
    cards = (
        (
            0.4,
            TINT,
            None,
            "Pre-registered: ",
            "the pass rule was fixed before I opened the test data, so either answer counts.",
        ),
        (
            5.1,
            WHITE,
            ACCENT,
            "Question 3 is responsible data release: ",
            "what a shared add-on gives away about each organization.",
        ),
    )
    for x, fill, line, lead, rest in cards:
        card = shape(slide, MSO_SHAPE.RECTANGLE, x, 3.75, 4.5, 1.5, fill=fill, line=line, weight=2)
        label(card, [[(lead, True, ACCENT), (rest, False, INK)]], BODY_PT, align=PP_ALIGN.LEFT)


SLIDES = (
    (
        TALK_TITLE,
        None,
        [
            "Name, PhD in Computing and Information Sciences, AI Software track, AWARE-AI advisor Dr. Reynold Bailey",
            "Coding agents that learn an organization's house style without giving it away",
            "Roadmap: problem, idea, evidence so far, the rest of the year, what comes next",
        ],
    ),
    (
        "Coding assistants miss an organization's house style, and learning it together can leak it",
        problem,
        [
            "Assistant connects directly; reviewer: use our helper. House rules live in review",
            "Pooling could help all, but pooled training can reveal each one's private practice",
            "Why care: an assistant on your team follows your rules without handing them out",
        ],
    ),
    (
        "Each organization labels which repositories train a shared add-on and which stay private",
        idea,
        [
            "Two small add-ons on one frozen open model: shared (federated learning) and private",
            "Each example is labelled by its repository, as the organization declares: an auditable line",
            "Three questions: where style lives (this year), does sharing pay, does the boundary hold",
        ],
    ),
    (
        "So far, on development data, add-ons learn something project-specific at OpenStack and Qt",
        evidence,
        [
            "Corpus: OpenStack, Wikimedia, Qt; pass rule registered on OSF in December",
            "Own vs sibling add-on on unseen reviews: own wins at OpenStack and Qt; any Wikimedia lead is negligible",
            "Planted fake rules found in every split; convention vs vocabulary still open",
        ],
    ),
    (
        "Alongside the study: a lab rotation, an oral paper, and talks",
        beyond,
        [
            "BONSAI rotation with Prof. Lange: 4 PRs (CI, memory fix, weight-copy bug, template)",
            "Hackathons: Best AI Model, Best Presentation",
            "IAAI-27 oral in Montréal next month; SCADS 2026 report; talks",
        ],
    ),
    (
        "Next, sealed test months answer question 1, then I test sharing and the boundary",
        timeline,
        [
            "Registered Dec 3: pass rule fixed before I opened the test data",
            "Sealed months open Feb 1; question 1 paper to ASE 2027, due Mar 10",
            "Then questions 2 and 3; question 3 is responsible data release",
        ],
    ),
)


def script_sections(text: str) -> list[tuple[str, str]]:
    parts = re.split(r"^## \d+\. (.+)$", text, flags=re.M)
    return [
        (parts[i].strip(), re.sub(r"<!--.*?-->", "", parts[i + 1], flags=re.S).strip()) for i in range(1, len(parts), 2)
    ]


def check_script(text: str) -> list[tuple[str, int]]:
    sections = script_sections(text)
    titles = [s[0] for s in SLIDES]
    if [t for t, _ in sections] != titles:
        raise SystemExit(f"script.md sections {[t for t, _ in sections]} do not match the slides {titles}")
    counts = [(t, len(body.split())) for t, body in sections]
    minutes = sum(n for _, n in counts) / WPM
    if minutes > BUDGET_MIN:
        raise SystemExit(f"script runs {minutes:.2f} min at {WPM} wpm, over the {BUDGET_MIN} min budget")
    return counts


def _slide_title(slide) -> str | None:
    return " ".join(slide.shapes.title.text_frame.text.split()) if slide.shapes.title is not None else None


def _text(shape) -> str:
    return shape.text_frame.text if shape.has_text_frame else ""


def _is_rule(shape) -> bool:
    """The title slide's rule: by name, or, since Google Slides renames shapes on import, by its exact
    look (a textless bar RULE_W wide, at most 0.1 in tall, filled with the accent as a plain colour)."""
    if shape.name == RULE:
        return True
    try:
        kind = shape.shape_type
    except NotImplementedError:  # a shape python-pptx cannot type, such as one with no geometry
        return False
    if kind != MSO_SHAPE_TYPE.AUTO_SHAPE or _text(shape).strip():
        return False
    if abs(shape.width - Inches(RULE_W)) > Inches(0.02) or shape.height > Inches(0.1):
        return False
    fill = shape.fill
    return fill.type == MSO_FILL.SOLID and fill.fore_color.type == MSO_COLOR_TYPE.RGB and fill.fore_color.rgb == ACCENT


def _presenter(slide) -> bool:
    """A past build's title slide: a text shape with AJ's name and advisor line (another trainee's slide
    may name the same advisor, never AJ)."""
    return any(NAME in _text(shp) and ADVISOR in _text(shp) for shp in slide.shapes)


def take_slot(prs, template) -> object:
    """Keep only AJ's slot and clear what a past build drew on it; return that slide.

    In the cohort deck the slot is titled with AJ's name. A past build's title slide (any title, so a
    retitled talk still matches) holds AJ's name and advisor line in one text box. What goes: text
    boxes with the advisor line (an older build's presenter lines included) and, on a past build's
    slide only, its rule. Placeholders and everything else on the slot stay.
    """
    ids = prs.slides._sldIdLst
    keep = [
        sid
        for sid, slide in zip(list(ids), prs.slides, strict=True)
        if _slide_title(slide) == NAME or _presenter(slide)
    ]
    if len(keep) != 1:
        where = [n for n, sid in enumerate(ids, 1) if sid in keep]
        raise SystemExit(
            f"expected one slide for AJ's slot in {template} (titled {NAME!r}, or a past build's title slide "
            f"with {NAME!r} and {ADVISOR!r} in one text box), found {len(keep)}: slides {where}"
        )
    for sid in list(ids):
        if sid is not keep[0]:
            prs.part.drop_rel(sid.rId)
            ids.remove(sid)
    # The kept slide keeps its old part name (slide2.xml, say); add_slide numbers new parts by count, so free it.
    prs.slides[0].part.partname = PackURI("/ppt/slides/slide1.xml")
    first = prs.slides[0]
    past = _presenter(first)
    for shp in [s for s in first.shapes if not s.is_placeholder and (ADVISOR in _text(s) or (past and _is_rule(s)))]:
        shp._element.getparent().remove(shp._element)
    return first


def build(template: pathlib.Path, out: pathlib.Path) -> None:
    if not template.is_file():
        raise SystemExit(
            f"template not found: {template}\n"
            "The AWARE-AI cohort symposium template is required to build these slides.\n"
            "Export the symposium deck from Google Slides (File > Download > Microsoft PowerPoint)\n"
            "as a .pptx file and pass its path, or derive it from the Desktop deck copy."
        )

    r = readings()
    script = fill(SCRIPT.read_text(), r)
    counts = check_script(script)

    prs = Presentation(str(template))
    first = take_slot(prs, template)
    layout = next(lay for lay in prs.slide_layouts if lay.name == "TITLE_ONLY")
    _, _, name_notes = SLIDES[0]
    name_slide(first)
    notes(first, name_notes)
    for heading, draw, bullets in SLIDES[1:]:
        slide = prs.slides.add_slide(layout)
        title(slide, heading)
        draw(slide, r) if draw is evidence else draw(slide)
        notes(slide, bullets)

    prs.core_properties.title = TALK_TITLE
    prs.core_properties.author = NAME
    out.mkdir(parents=True, exist_ok=True)
    prs.save(str(out / "aware-ai-midpoint-2027.pptx"))
    (out / "script.md").write_text(script)
    total = sum(n for _, n in counts)
    for t, n in counts:
        print(f"{n:4d} words  {n / WPM * 60:5.0f} s  {t}")
    print(f"{total:4d} words  {total / WPM:.2f} min at {WPM} wpm (budget {BUDGET_MIN} min)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    build(pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]))
