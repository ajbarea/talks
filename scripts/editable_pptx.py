#!/usr/bin/env python3
"""Export a talk as a .pptx whose text stays editable, for co-presenters to split and comment on.

The graphe:slides `pptx` export puts one picture on each slide, which a co-presenter cannot edit.
This export opens the web deck in Chromium at 1920x1080 with every fragment shown and motion at
its end state, reads what each slide draws, and rebuilds it from native parts: every run of text
becomes a text box at its place and size (font, weight, colour and alignment kept), every filled
or bordered box a rectangle, every dot an oval, and a figure drawn in SVG its own rectangles,
lines and text. An SVG with no text, or with a part pptx cannot draw natively (a curve, a polygon,
an image), goes in as a picture, as do images, canvases, videos and embedded pages; what CSS draws
in ::before and ::after is read like any element. Each talk
slide's speaker notes hold its script.md section with today's figures; a backup slide's hold its
short notes.

    uv run --with playwright==1.63.0 --with python-pptx==1.0.2 python scripts/editable_pptx.py makesense out.pptx
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys
import tempfile

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import script_length  # noqa: E402

EMU = 9525  # one CSS pixel of the 1280x720 slide canvas; 1280 of them span 13.333 in
FONTS = {"mono": "Courier New", "sans": "Arial"}  # when the page names no font family
ALIGN = {"center": PP_ALIGN.CENTER, "right": PP_ALIGN.RIGHT, "end": PP_ALIGN.RIGHT, "justify": PP_ALIGN.JUSTIFY}

# Runs in the page: list what slide i draws, once SHOW has put it on screen whole.
# Its header comment is dropped: Playwright reads a string as an expression to return, and a
# leading comment line would leave it returning nothing.
READ = re.sub(r"\A(?:\s*//[^\n]*\n)+", "", (ROOT / "scripts" / "editable_pptx.js").read_text(encoding="utf-8"))
SHOW = """(i) => {
  Reveal.slide(i, 0);
  while (Reveal.nextFragment()) {}
  const s = document.querySelectorAll('.reveal .slides > section')[i];
  for (const f of s.querySelectorAll('.fragment')) f.classList.add('visible');
}"""
IDS = "[...document.querySelectorAll('.reveal .slides > section')].map((s) => s.id)"


def rgb(c: list[float] | None, ground: list[float]) -> RGBColor | None:
    """A CSS colour flattened onto the ground colour, since pptx fills here carry no alpha."""
    if not c:
        return None
    a = c[3]
    return RGBColor(*(round(a * c[j] + (1 - a) * ground[j]) for j in range(3)))


def emu(px: float) -> Emu:
    return Emu(round(px * EMU))


def set_dash(line, style: str) -> None:
    if style in ("dashed", "dash"):
        ln = line._get_or_add_ln()
        ln.append(ln.makeelement(qn("a:prstDash"), {"val": "dash"}))
    elif style == "dotted":
        ln = line._get_or_add_ln()
        ln.append(ln.makeelement(qn("a:prstDash"), {"val": "sysDot"}))


def add_box(slide, it: dict, ground: list[float]) -> None:
    rounded = it["radius"] > 1
    oval = it["kind"] == "oval" or (
        rounded and it["radius"] >= min(it["w"], it["h"]) / 2 - 0.5 and abs(it["w"] - it["h"]) < 2
    )
    kind = MSO_SHAPE.OVAL if oval else MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    sh = slide.shapes.add_shape(kind, emu(it["x"]), emu(it["y"]), emu(max(it["w"], 0.5)), emu(max(it["h"], 0.5)))
    if kind == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = min(0.5, it["radius"] / max(1, min(it["w"], it["h"])))
    if it["fill"]:
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(it["fill"], ground)
    else:
        sh.fill.background()
    if it["line"]:
        sh.line.color.rgb = rgb(it["line"]["c"], ground)
        sh.line.width = emu(it["line"]["w"])
        set_dash(sh.line, it["line"]["dash"])
    else:
        sh.line.fill.background()
    sh.shadow.inherit = False
    sh.text_frame.text = ""


def add_line(slide, x1, y1, x2, y2, width, color, dash, arrow) -> None:
    ln = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, emu(x1), emu(y1), emu(x2), emu(y2))
    ln.line.color.rgb = color
    ln.line.width = emu(width if width == width and width > 0.75 else 0.75)  # NaN or hairline: a visible hairline
    set_dash(ln.line, dash)
    if arrow:
        lnx = ln.line._get_or_add_ln()
        lnx.append(lnx.makeelement(qn("a:tailEnd"), {"type": "triangle", "w": "med", "len": "med"}))


def link_to_slide(slide, run, target) -> None:
    """Make a run jump to another slide of the deck, as an in-deck link did on the web."""
    rid = slide.part.relate_to(target.part, RT.SLIDE)
    rpr = run._r.get_or_add_rPr()
    rpr.add_hlinkClick(rid).set("action", "ppaction://hlinksldjump")


def add_text(slide, it: dict, ground: list[float], jumps: list | None = None) -> None:
    """One text box; a run that jumps within the deck is queued in `jumps` until every slide exists."""
    runs = [r for r in it["runs"] if r["t"]]
    if not runs or not "".join(r["t"] for r in runs).strip():
        return
    # Slack for a renderer whose glyph widths differ from Chromium's. Google Slides wraps every
    # text box to its width (it drops "do not wrap"), so a one-line label gets room to spare.
    pad = max(16.0, it["w"] * 0.3) if it.get("one") else max(4.0, it["w"] * 0.04)
    shift = {"center": pad / 2, "right": pad, "end": pad}.get(it["align"], 0)
    x = it["x"] - shift
    tb = slide.shapes.add_textbox(emu(x), emu(it["y"]), emu(it["w"] + pad), emu(it["h"]))
    if it.get("rot"):
        tb.rotation = it["rot"]
        # A text box rotates about its centre; keep the drawn text's centre where Chromium put it.
        w, h = it["h"] + pad, it["w"]
        cx, cy = it["x"] + it["w"] / 2, it["y"] + it["h"] / 2
        tb.left, tb.top, tb.width, tb.height = emu(cx - w / 2), emu(cy - h / 2), emu(w), emu(h)
    tf = tb.text_frame
    tf.word_wrap = not (it.get("rot") or it.get("one"))
    tf.auto_size = None
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, side, 0)
    tf.vertical_anchor = MSO_ANCHOR.TOP
    align = ALIGN.get(it["align"], PP_ALIGN.LEFT)
    # As a multiple: Google Slides keeps proportional spacing but not an exact point pitch.
    # A multiple of 1 is the font's own line height, 1.3 em for Atkinson Hyperlegible.
    spacing = None
    if it.get("lh") and it["h"] > it["lh"] * 1.5:
        spacing = round(it["lh"] / (1.3 * max(x["size"] for x in runs)), 2)

    def paragraph(para):
        para.alignment = align
        if spacing:
            para.line_spacing = spacing
        return para

    para = paragraph(tf.paragraphs[0])
    first = True
    for r in runs:
        text = r["t"]
        if first:
            text = text.lstrip()
        run = para.add_run()
        run.text = text
        f = run.font
        f.size = Pt(round(r["size"] * 0.75 * 2) / 2)
        f.bold = r["w"] >= 600
        f.italic = r["i"]
        f.name = r.get("fn") or FONTS[r["f"]]
        col = rgb(r["c"], ground)
        if col is not None:
            f.color.rgb = col
        if r.get("sup"):
            run._r.get_or_add_rPr().set("baseline", "30000")
        if r.get("u"):
            f.underline = True
        if r.get("href"):
            run.hyperlink.address = r["href"]
        elif r.get("jump") and jumps is not None:
            jumps.append((slide, run, r["jump"]))
        first = False
        if r.get("br"):
            para = paragraph(tf.add_paragraph())
            first = True


def notes_for(talk: str, n_talk: int) -> list[str]:
    """Each talk slide's script section, with today's figures filled in."""
    md = (ROOT / talk / "script.md").read_text(encoding="utf-8")
    filled = script_length.render(md, script_length.deck_data(talk))
    secs = script_length.sections(filled)
    if len(secs) != n_talk:
        raise SystemExit(f"{talk}: script.md has {len(secs)} sections for {n_talk} talk slides")
    return [body.strip() for _, body in secs]


def export(talk: str, out: pathlib.Path) -> int:
    deck = ROOT / talk / "index.html"
    n_talk = script_length.talk_slides(deck.read_text(encoding="utf-8"))
    script = notes_for(talk, n_talk)
    prs = Presentation()
    prs.slide_width, prs.slide_height = emu(1280), emu(720)
    blank = prs.slide_layouts[6]
    from playwright.sync_api import sync_playwright  # a browser only for the export itself

    with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1920, "height": 1080}, reduced_motion="reduce")
        page.goto(deck.as_uri() + "#/0")
        page.wait_for_function("window.Reveal && Reveal.isReady()")
        page.evaluate("document.fonts.ready")
        ids = page.evaluate(IDS)
        n = len(ids)
        jumps: list = []
        for i in range(n):
            page.evaluate(SHOW, i)
            page.wait_for_timeout(150)  # layout settles on the new slide
            data = page.evaluate(READ, i)
            ground = data["bg"] or [241, 244, 246, 1]
            slide = prs.slides.add_slide(blank)
            bg = slide.background.fill
            bg.solid()
            bg.fore_color.rgb = rgb(ground, ground)
            # Shapes in document order, then every text above them, as the page paints inline text.
            for it in sorted(data["items"], key=lambda d: (d["kind"] == "text", d["z"])):
                if it["kind"] in ("box", "oval"):
                    add_box(slide, it, ground)
                elif it["kind"] == "edge" and it["dash"] in ("dashed", "dotted"):
                    # Along the border's centre line: a bar wider than tall is a horizontal rule.
                    x, y, w, h = it["x"], it["y"], it["w"], it["h"]
                    ends = (x, y + h / 2, x + w, y + h / 2) if w >= h else (x + w / 2, y, x + w / 2, y + h)
                    add_line(slide, *ends, it["lw"], rgb(it["c"], ground), it["dash"], False)
                elif it["kind"] == "edge":  # a one-sided border: a filled bar of its width
                    bar = {
                        "x": it["x"],
                        "y": it["y"],
                        "w": it["w"] or it["lw"],
                        "h": it["h"] or it["lw"],
                        "fill": it["c"],
                        "radius": 0,
                        "line": None,
                        "kind": "box",
                    }
                    add_box(slide, bar, ground)
                elif it["kind"] == "line":
                    add_line(
                        slide,
                        it["x1"],
                        it["y1"],
                        it["x2"],
                        it["y2"],
                        it["lw"],
                        rgb(it["c"], ground),
                        it["dash"],
                        it["arrow"],
                    )
                elif it["kind"] == "pic":
                    shot = pathlib.Path(tmp) / f"s{i}-{it['shot']}.png"
                    page.locator(f".reveal .slides > section >> nth={i}").locator(
                        f"[data-shot='{it['shot']}']"
                    ).screenshot(path=str(shot), omit_background=True)
                    slide.shapes.add_picture(str(shot), emu(it["x"]), emu(it["y"]), emu(it["w"]), emu(it["h"]))
                elif it["kind"] == "text":
                    add_text(slide, it, ground, jumps)
            text = script[i] if i < n_talk else re.sub(r"\n{2,}", "\n", data["notes"]).strip()
            slide.notes_slide.notes_text_frame.text = text
        browser.close()
    for slide, run, target in jumps:
        if target in ids:
            link_to_slide(slide, run, prs.slides[ids.index(target)])
        else:
            print(f"warning: a link to #/{target} names no slide; left as plain text", file=sys.stderr)
    prs.core_properties.author = prs.core_properties.last_modified_by = ""
    prs.save(out)
    return n


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("talk", help="a talk folder, such as makesense")
    ap.add_argument("out", type=pathlib.Path, help="the .pptx to write")
    a = ap.parse_args(argv)
    n = export(a.talk, a.out)
    print(f"{a.out}: {n} slides, editable text, script in the notes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
