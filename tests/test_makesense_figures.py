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
