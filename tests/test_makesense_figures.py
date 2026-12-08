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
    paper.values, paper.sources, paper.checked, paper.parts = {}, [], set(), {}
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
    assert figures.number("Twenty-four") == 24
    for unknown in ("sixteen", "Fourteen", "twenty-ten", "forty-two"):
        with pytest.raises(figures.Missing, match="not a number word"):
            figures.number(unknown)


def test_a_number_pattern_reads_the_whole_number_word() -> None:
    figures = _figures()
    paper = _paper(figures, ["so twenty-four governed queries ran", "and 12 more"])
    paper.read("appendices.tex", r"<num> governed queries", "q")
    paper.read("appendices.tex", r"and <num> more", "m")
    assert paper.values == {"q": 24, "m": 12}


def test_a_share_rounds_halves_up_as_the_paper_does() -> None:
    figures = _figures()
    assert [figures.pct(5, 8), figures.pct(6, 8), figures.pct(450, 541), figures.pct(1, 3)] == [63, 75, 83, 33]


def test_rows_skips_a_commented_out_row() -> None:
    figures = _figures()
    table = TABLE[:4] + [r"% Codex & GPT-5.5 & 57 & 2.67 \\"] + TABLE[4:]
    assert len(_paper(figures, table).rows("appendices.tex", 1, len(table), 4)) == 3


def test_a_table_binds_only_its_columns_and_a_star_matches_one_key() -> None:
    figures = _figures()
    refs = {"t.*.x"}
    assert figures.shown("t.0.x", refs) and figures.shown("t.11.x", refs)
    assert not figures.shown("t.0.y", refs) and not figures.shown("t", refs)
    values = {"t": {"0": {"x": 1, "y": 2}}}
    assert figures.to_lists(figures.prune(values, refs)) == {"t": [{"x": 1}]}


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


def _resolves(data: object, path: str) -> bool:
    """`path` names a value in `data`; a * segment (a table column) must resolve in every row."""
    node: object = data
    keys = path.split(".")
    for n, key in enumerate(keys):
        if key == "*":
            rest = ".".join(keys[n + 1 :])
            return isinstance(node, list) and bool(node) and all(_resolves(row, rest) for row in node)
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


# The one script heading that differs from its slide's title on purpose: the agenda, shortened.
HEADINGS_THAT_DIFFER = {2}


def _talk_titles() -> list[str]:
    """Each talk slide's title, with every bound span written as its {path}, as the script writes it."""
    html = (DECK / "index.html").read_text(encoding="utf-8")
    talk = html.split('<section id="faq"', 1)[0]
    titles = []
    for section in re.findall(r"<section\b.*?</section>", talk, re.S):
        heading = re.search(r"<h[12]>(.*?)</h[12]>", section, re.S).group(1)
        heading = re.sub(r'<span data-value="([^"]*)"></span>', r"{\1}", heading)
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


def _copy(figures, tmp_path: Path) -> tuple[Path, Path]:
    """A copy of the paper and of the deck's page and script, for edits that must stop the build."""
    if not figures.PAPER.is_dir():
        pytest.skip("needs a scads-makesense checkout (set MAKESENSE)")
    paper, deck = tmp_path / "paper", tmp_path / "deck"
    paper.mkdir()
    deck.mkdir()
    for name in ("barea.tex", "appendices.tex"):
        (paper / name).write_text((figures.PAPER / name).read_text(encoding="utf-8"), encoding="utf-8")
    for name in ("index.html", "script.md"):
        (deck / name).write_text((DECK / name).read_text(encoding="utf-8"), encoding="utf-8")
    return paper, deck


B, A, PAGE = "barea.tex", "appendices.tex", "index.html"
# One edit per check in figures.py, keyed by the check's [id]: the edit is the smallest change to
# the paper (or the slides) that the deck would otherwise misreport.
EDITS = {
    "pilot-cells": (
        B,
        "each of the twelve principal-by-connector cells",
        "each of the eleven principal-by-connector cells",
    ),
    "table3-share:base": (B, r"Red team: baseline & 6/8 ungated", r"Red team: baseline & 5/8 ungated"),
    "incidental": (B, r"Red team: baseline & 6/8 ungated (75\%)", r"Red team: baseline & 5/8 ungated (63\%)"),
    "redteam-rate": (A, r"validate layer) & 75\%", r"validate layer) & 74\%"),
    # A check with several parts gets one edit per part, keyed [id]:part.
    "table3-share:killed": (B, r"450/541 mutants killed (83\%)", r"450/541 mutants killed (84\%)"),
    "table3-share:after": (B, r"0/10 ungated (0\%)", r"0/10 ungated (1\%)"),
    "battery-range:of": (B, "correctness ranged from 46 to 57 of 60", "correctness ranged from 46 to 57 of 58"),
    "redteam-count": (A, r"Executed ungated (leak) & 6", r"Executed ungated (leak) & 5"),
    "battery-rows": (
        B,
        "across four Claude-family model configurations",
        "across five Claude-family model configurations",
    ),
    "battery-range:low": (A, "Haiku 4.5 & 46 &", "Haiku 4.5 & 45 &"),
    "battery-range:high": (B, "ranged from 46 to 57 of 60", "ranged from 46 to 56 of 60"),
    "battery-names": (A, "Fable 5 & 57 & 27/3/0", "Fable 6 & 57 & 27/3/0"),
    "shop-one": (A, "OpenCode & DeepSeek v3.2 & 49", "Codex & DeepSeek v3.2 & 49"),
    "dagger-one": (A, "OpenCode & GPT-5.5 & 56 &", r"OpenCode & GPT-5.5 & 56$^{\dagger}$ &"),
    "spread:low": (A, "correctness spreads (49 of 58", "correctness spreads (48 of 58"),
    "spread:lowOf": (A, "correctness spreads (49 of 58 to", "correctness spreads (49 of 60 to"),
    "spread:high": (A, "to 58 of 60)", "to 57 of 60)"),
    "spread:highOf": (A, "to 58 of 60)", "to 58 of 58)"),
    "postures-count": (PAGE, 'data-value="postures.8.control"', 'data-value="postures.7.control"'),
    "path-count": (PAGE, 'data-value="path.3.stage"', 'data-value="path.2.stage"'),
}


def test_every_check_has_an_edit_that_trips_it() -> None:
    """A check with no case here is a check nothing proves can fail."""
    source = (DECK / "figures.py").read_text(encoding="utf-8")
    ids = set(re.findall(r'f?"\[([a-z0-9-]+)\] ', source))
    cased = {key.split(":")[0] for key in EDITS} | {"unshown"}
    assert ids == cased, ids ^ cased


@pytest.mark.parametrize("check_id", sorted(EDITS))
def test_an_edit_the_slides_would_misreport_trips_its_check(tmp_path, check_id) -> None:
    figures = _figures()
    paper, deck = _copy(figures, tmp_path)
    name, old, new = EDITS[check_id]
    target = (deck if name == PAGE else paper) / name
    text = target.read_text(encoding="utf-8")
    assert text.count(old) == 1, old
    target.write_text(text.replace(old, new), encoding="utf-8")
    figures.PAPER, figures.HERE = paper, deck
    check, _, part = check_id.partition(":")
    with pytest.raises(figures.Missing, match=re.escape(f"[{check}] ") + (rf".*\({part}\)" if part else "")):
        figures.build()


def test_each_part_of_a_many_part_check_has_its_own_edit(tmp_path) -> None:
    """A part with no [id]:part edit is a comparison nothing proves can fail."""
    figures = _figures()
    figures.PAPER, figures.HERE = _copy(figures, tmp_path)
    parts = figures.build().parts
    assert {"table3-share", "battery-range", "spread"} <= set(parts), parts
    declared = {f"{check}:{part}" for check, names in parts.items() for part in names}
    keyed = {key for key in EDITS if key.split(":")[0] in parts}
    assert declared == keyed, declared ^ keyed


def test_a_value_read_but_neither_shown_nor_checked_stops_the_build(tmp_path) -> None:
    figures = _figures()
    paper, deck = _copy(figures, tmp_path)
    figures.PAPER, figures.HERE = paper, deck
    built = figures.build()
    figures.render(built)
    built.put("unused.value", 1, "barea.tex:1")
    with pytest.raises(figures.Missing, match=re.escape("[unshown] unused.value")):
        figures.render(built)


def test_a_check_without_an_id_is_refused() -> None:
    figures = _figures()
    with pytest.raises(ValueError, match="without an"):
        _paper(figures, []).check(True, "no id here")


@pytest.mark.parametrize(("table", "slide"), [("postures", 13), ("path", 14)])
def test_each_talk_slide_row_is_a_row_of_the_committed_data(table, slide) -> None:
    """Runs in CI without the paper: a slide that drops or doubles a Table 2 or Table 4 row fails."""
    html = (DECK / "index.html").read_text(encoding="utf-8")
    first = "control" if table == "postures" else "stage"
    on_slide = re.findall(rf'data-value="{table}\.(\d+)\.{first}"', html)
    assert sorted(map(int, on_slide)) == list(range(len(_data()[table]))), (slide, on_slide)


def test_a_table_mark_column_is_bound_and_ships() -> None:
    figures = _figures()
    html = (DECK / "index.html").read_text(encoding="utf-8")
    assert 'data-mark="shopped"' in html
    assert "matrix.table.*.shopped" in figures.bound_paths()
    assert all(isinstance(row["shopped"], bool) for row in _data()["matrix"]["table"])


def test_a_number_pattern_never_reads_the_tail_of_a_longer_numeral() -> None:
    figures = _figures()
    for line in ("ran 1,012 governed queries", "ran 0.12 governed queries"):
        with pytest.raises(figures.Missing, match="0 lines match"):
            _paper(figures, [line]).read("appendices.tex", r"<num> governed queries", "q")
    for line in ("it ran 1,012", "it ran 12.5"):
        with pytest.raises(figures.Missing, match="0 lines match"):
            _paper(figures, [line]).read("appendices.tex", r"ran <num>", "q")


def test_bound_paths_binds_a_tables_declared_columns_only(tmp_path) -> None:
    figures = _figures()
    figures.HERE = tmp_path
    page = tmp_path / "index.html"
    page.write_text(
        '<table data-rows="t" data-cols="a,b" data-mark="m" data-group="g"></table><ul data-cells10="u"></ul>'
        '<table data-rows="u" data-cols="c"></table>',
        encoding="utf-8",
    )
    refs = figures.bound_paths()
    assert {"t.*.a", "t.*.b", "t.*.m", "t.*.g", "u", "u.*.c"} <= refs and "t" not in refs
    page.write_text('<table data-rows="t"></table>', encoding="utf-8")
    with pytest.raises(figures.Missing, match="no data-cols"):
        figures.bound_paths()


def test_each_matrix_row_keeps_the_block_heading_above_it() -> None:
    figures = _figures()
    lines = [
        "\\begin{tabular}{llcc}",
        "\\multicolumn{4}{l}{\\emph{Harness effect (model held constant)}} \\\\",
        "a & b & 1 & 2 \\\\",
        "\\multicolumn{4}{l}{\\emph{Model effect}} \\\\",
        "c & d & 3 & 4 \\\\",
        "\\end{tabular}",
    ]
    assert figures.row_blocks(lines, 1, 6, [3, 5], "a.tex") == [
        ("Harness effect (model held constant)", 2),
        ("Model effect", 4),
    ]
    with pytest.raises(figures.Missing, match="under no block heading"):
        figures.row_blocks(lines, 1, 6, [2], "a.tex")
    # A commented-out heading is no heading, and a heading may hold braces of its own.
    lines[3] = "% " + lines[3]
    assert figures.row_blocks(lines, 1, 6, [5], "a.tex") == [("Harness effect (model held constant)", 2)]
    lines[3] = "\\multicolumn{4}{c|}{\\emph{Model effect (\\textsc{gpt})}} \\\\"
    assert figures.row_blocks(lines, 1, 6, [5], "a.tex")[0][0].startswith("Model effect (")


def test_the_matrix_slide_groups_rows_by_block() -> None:
    html = (DECK / "index.html").read_text(encoding="utf-8")
    assert 'data-rows="matrix.table"' in html and 'data-group="block"' in html
    blocks = [row["block"] for row in _data()["matrix"]["table"]]
    runs = [b for i, b in enumerate(blocks) if i == 0 or b != blocks[i - 1]]
    assert len(runs) == len(set(runs)) == 3, blocks
