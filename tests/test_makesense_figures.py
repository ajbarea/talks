"""Controls for the makesense deck's figure reader, runnable without the private paper.

The paper (scads-makesense) is private, so CI cannot run `figures.py --check`. These tests feed
figures.py small LaTeX tables and words in the shapes the paper uses, and check that the
committed data covers every path the slides and script bind.
"""

from __future__ import annotations

import importlib.util
import json
import re
from pathlib import Path

import pytest

DECK = Path(__file__).resolve().parents[1] / "makesense"


def _figures():
    spec = importlib.util.spec_from_file_location("makesense_figures", DECK / "figures.py")
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _paper(figures, lines: list[str]):
    """A Paper holding `lines` as appendices.tex, without reading the real files."""
    paper = figures.Paper.__new__(figures.Paper)
    paper.lines = {"appendices.tex": lines}
    paper.values, paper.sources = {}, []
    return paper


TABLE = [
    r"Harness & Model & Correct. /60 & Gov. /3 \\",
    r"\midrule",
    r"\multicolumn{4}{l}{\emph{Model effect}} \\",
    r"Claude Code & Sonnet 5 & 56 & 2.50 \\",
    r"OpenCode & DeepSeek v3.2 & 49$^{\dagger}$ & 1.67 \\[2pt]",
    r"Codex & R\&D & 57 & 2.67 \\ \hline",
    r"\bottomrule",
    r"\label{tab:x}",
]


def test_rows_keeps_every_row_shape_and_marks_the_dagger() -> None:
    figures = _figures()
    rows = _paper(figures, TABLE).rows("appendices.tex", 1, len(TABLE), 4)
    assert [r[0] for r in rows] == [
        ["Claude Code", "Sonnet 5", "56", "2.50"],
        ["OpenCode", "DeepSeek v3.2", "49", "1.67"],
        ["Codex", "R&D", "57", "2.67"],
    ]
    assert [r[1] for r in rows] == [False, True, False]


def test_rows_stops_on_a_line_with_no_row_break() -> None:
    figures = _figures()
    broken = TABLE[:4] + [r"OpenCode & GPT-5.5 & 56 & 2.67"] + TABLE[4:]
    with pytest.raises(figures.Missing, match="no row break"):
        _paper(figures, broken).rows("appendices.tex", 1, len(broken), 4)


def test_rows_stops_on_a_wrong_cell_count() -> None:
    figures = _figures()
    with pytest.raises(figures.Missing, match="cells, expected"):
        _paper(figures, TABLE).rows("appendices.tex", 1, len(TABLE), 5)


def test_a_number_word_it_does_not_know_stops_the_build() -> None:
    figures = _figures()
    assert figures.number("twelve") == 12
    assert figures.number("41") == 41
    assert figures.number("Fable 5") == "Fable 5"
    with pytest.raises(figures.Missing, match="not a number word"):
        figures.number("sixteen")


def test_one_requires_exactly_one_matching_line() -> None:
    figures = _figures()
    paper = _paper(figures, ["through nine governed connectors", "x", "through nine governed connectors"])
    with pytest.raises(figures.Missing, match="2 lines match"):
        paper.read("appendices.tex", r"through (nine) governed connectors", "n")


def test_prune_keeps_bound_paths_and_their_subtrees_only() -> None:
    figures = _figures()
    values = {"a": {"b": 1, "c": 2}, "t": {"0": {"x": 1}, "1": {"x": 2}}}
    pruned = figures.to_lists(figures.prune(values, {"a.b", "t"}))
    assert pruned == {"a": {"b": 1}, "t": [{"x": 1}, {"x": 2}]}


def _data() -> dict:
    text = (DECK / "data" / "readings.js").read_text(encoding="utf-8")
    return json.loads(re.search(r"window\.DECK_DATA = (\{.*\});", text, re.S).group(1))


def _resolves(data: dict, path: str) -> bool:
    node: object = data
    for key in path.split("."):
        if isinstance(node, list) and key.isdigit() and int(key) < len(node):
            node = node[int(key)]
        elif isinstance(node, dict) and key in node:
            node = node[key]
        else:
            return False
    return True


def test_every_bound_path_is_in_the_committed_data() -> None:
    """A path a slide, label or script names but the data lacks would show '[missing ...]'."""
    figures = _figures()
    data = _data()
    html = (DECK / "index.html").read_text(encoding="utf-8")
    refs = figures.bound_paths() | set(
        re.findall(r"\{([A-Za-z][\w.]*)\}", " ".join(re.findall(r'data-aria="([^"]+)"', html)))
    )
    missing = sorted(r for r in refs if not _resolves(data, r))
    assert not missing, missing
    assert len(refs) > 100, len(refs)


# Script headings that differ from their slide's title on purpose: the title slide (the paper's
# name), the agenda (shortened), and a title whose figures read badly as a heading.
HEADINGS_THAT_DIFFER = {1, 2, 11}


def _talk_titles() -> list[str]:
    html = (DECK / "index.html").read_text(encoding="utf-8")
    talk = html.split('<section id="faq"', 1)[0]
    titles = []
    for section in re.findall(r"<section\b.*?</section>", talk, re.S):
        heading = re.search(r"<h[12]>(.*?)</h[12]>", section, re.S).group(1)
        heading = re.sub(r'<span data-value="[^"]*"></span>', "", heading)
        titles.append(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", heading)).strip())
    return titles


def test_each_script_heading_matches_its_slide_title() -> None:
    """A title narrowed on the slide must be narrowed in the script the presenter reads too."""
    script = (DECK / "script.md").read_text(encoding="utf-8")
    headings = re.findall(r"^## (\d+)\. (.+)$", script, re.M)
    titles = _talk_titles()
    assert len(headings) == len(titles)
    for (n, heading), title in zip(headings, titles, strict=True):
        if int(n) not in HEADINGS_THAT_DIFFER:
            assert heading == title, (n, heading, title)


_PAPER_DIR = Path(__file__).resolve().parents[1].parent / "scads-makesense"


def _paper_copy(tmp_path: Path, figures) -> Path:
    if not figures.PAPER.is_dir():
        pytest.skip("needs a scads-makesense checkout (set MAKESENSE)")
    target = tmp_path / "paper"
    target.mkdir()
    for name in ("barea.tex", "appendices.tex"):
        (target / name).write_text((figures.PAPER / name).read_text(encoding="utf-8"), encoding="utf-8")
    return target


@pytest.mark.parametrize(
    ("name", "old", "new", "reason"),
    [
        ("appendices.tex", "Haiku 4.5 & 46 &", "Haiku 4.5 & 45 &", "correctness range"),
        ("appendices.tex", "OpenCode & GPT-5.5 & 56 &", "OpenCode & GPT-5.5 & 56$^{\\dagger}$ &", "dagger exactly one"),
        ("appendices.tex", "Fable 5 & 57 & 27/3/0", "Fable 6 & 57 & 27/3/0", "model names"),
        ("barea.tex", "Red team: baseline & 6/8", "Red team: baseline & 5/8", "Table 3 share"),
        ("barea.tex", "and two more paused only incidentally", "and three more paused only incidentally", "incidental"),
    ],
)
def test_a_paper_edit_the_slides_would_misreport_stops_the_build(tmp_path, name, old, new, reason) -> None:
    figures = _figures()
    paper = _paper_copy(tmp_path, figures)
    text = (paper / name).read_text(encoding="utf-8")
    assert text.count(old) == 1, old
    (paper / name).write_text(text.replace(old, new), encoding="utf-8")
    figures.PAPER = paper
    with pytest.raises(figures.Missing, match=reason):
        figures.build()
