#!/usr/bin/env python3
"""Every number and table cell on the makesense IAAI-27 slides, read from the paper's source.

Reads `barea.tex` and `appendices.tex` (the IAAI-27 camera-ready and its extended version's
appendices) from a scads-makesense checkout and writes `data/readings.js`, the values the slides
and `script.md` bind to, and `data/SOURCES.md`, which names the file and line of every value.
Each value is matched by a pattern that must hit exactly one line of its file, so a sentence the
paper changes or drops stops the build instead of leaving a stale slide. Words the paper spells
out ("twelve") become numerals here, and counts the paper implies (six floor rules: three named
and three grant rules) are computed, never typed.

    python figures.py            # write data/readings.js and data/SOURCES.md
    python figures.py --check    # are they current?

MAKESENSE points at a scads-makesense checkout; the default is a sibling of this repository. That
repository is private, so CI has no checkout: there `--check` says so and passes, and the check
runs on a machine that has the paper.
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
# A sibling of this checkout, or of the main checkout when this one is a worktree under .claude/worktrees/.
_SIBLINGS = [HERE.parents[n] / "scads-makesense" for n in (1, 4) if len(HERE.parents) > n]
MAKESENSE = pathlib.Path(os.environ.get("MAKESENSE") or next((s for s in _SIBLINGS if s.is_dir()), _SIBLINGS[0]))
PAPER = MAKESENSE / "makesense" / "manuscripts" / "iaai-2027"
READINGS = HERE / "data" / "readings.js"
SOURCES = HERE / "data" / "SOURCES.md"

WORDS = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8,
    "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fifteen": 15,
    "twenty": 20, "thirty": 30,
}  # fmt: skip
MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]  # fmt: skip


ROW_SPLIT = re.compile(r"(?<!\\)&")
ROW_END = re.compile(r"\\\\(\[[^\]]*\])?\s*(\\(hline|midrule|bottomrule))?\s*$")
DAGGER = r"$^{\dagger}$"
# What <num> in a read pattern stands for: a whole numeral or number word, hyphenated ones included,
# never the tail of a longer one ("four" out of "twenty-four", "12" out of "1,012" or "0.12").
NUM = r"(?<![\w.,-])([A-Za-z]+(?:-[A-Za-z]+)*|\d+)(?![\w-]|[.,]\d)"


class Missing(SystemExit):
    pass


def number(text: str) -> int | float | str:
    """A numeral or a spelled-out number as a number; anything else unchanged."""
    word = text.strip().lower()
    if word in WORDS:
        return WORDS[word]
    tens, _, unit = word.partition("-")
    if WORDS.get(tens, 0) >= 20 and WORDS[tens] % 10 == 0 and 1 <= WORDS.get(unit, 0) <= 9:
        return WORDS[tens] + WORDS[unit]
    if re.fullmatch(r"\d+", word):
        return int(word)
    if re.fullmatch(r"\d+\.\d+", word):
        return float(word) if not word.endswith("0") else text.strip()
    if re.fullmatch(r"[a-z]+(-[a-z]+)*", word):
        raise Missing(f"{text!r} is not a number word figures.py knows; add it to WORDS")
    return text.strip()


def pct(part: int, whole: int) -> int:
    """A share as a whole percent, halves rounded up as the paper rounds (5 of 8 is 63)."""
    return (200 * part + whole) // (2 * whole)


def plain(tex: str) -> str:
    """LaTeX table or sentence text as it reads on a slide."""
    out = re.sub(r"\\texttt\{([^}]*)\}", r"\1", tex)
    out = re.sub(r"\\emph\{([^}]*)\}", r"\1", out)
    out = out.replace(DAGGER, "").replace("\\&", "&")
    out = out.replace("\\_", "_").replace("\\%", "%").replace("``", "\u201c").replace("''", "\u201d")
    out = out.replace("--", "\u2013").replace("~", " ")
    return re.sub(r"\s+", " ", out).strip()


class Paper:
    def __init__(self) -> None:
        self.lines: dict[str, list[str]] = {}
        for name in ("barea.tex", "appendices.tex"):
            path = PAPER / name
            if not path.is_file():
                raise Missing(f"missing {path}; the deck's numbers come from scads-makesense")
            self.lines[name] = path.read_text(encoding="utf-8").splitlines()
        self.values: dict = {}
        self.sources: list[tuple[str, str, str]] = []
        self.checked: set[str] = set()
        self.parts: dict[str, tuple[str, ...]] = {}

    def check(self, ok: bool, message: str, *paths: str) -> None:
        """Stop unless `ok`; record `paths` (or their subtrees) as values a check reads.

        `message` starts with a unique [id], which tests/test_makesense_figures.py matches: each id
        needs a paper or slide edit there that trips it, so no check goes untested.
        """
        if not re.match(r"\[[a-z0-9-]+\] ", message):
            raise ValueError(f"check message without an [id]: {message!r}")
        if not ok:
            raise Missing(message)
        self.checked.update(paths)

    def same(self, message: str, pairs: dict[str, tuple], *paths: str) -> None:
        """`check` that each named part's two values are equal. The parts are recorded, and
        tests/test_makesense_figures.py needs one [id]:part edit per part, so no part goes untested."""
        self.parts[message[1 : message.index("]")]] = tuple(pairs)
        wrong = [name for name, (got, want) in pairs.items() if got != want]
        self.check(not wrong, f"{message} ({', '.join(wrong)})", *paths)

    def one(self, name: str, pattern: str) -> tuple[re.Match, int]:
        """The single line of `name` that `pattern` matches, and its line number; <num> is NUM."""
        pattern = pattern.replace("<num>", NUM)
        hits = [(m, i) for i, line in enumerate(self.lines[name], 1) if (m := re.search(pattern, line))]
        if len(hits) != 1:
            raise Missing(f"{name}: {len(hits)} lines match {pattern!r}; expected exactly one")
        return hits[0]

    def put(self, path: str, value, where: str) -> None:
        node = self.values
        *parents, leaf = path.split(".")
        for key in parents:
            node = node.setdefault(key, {})
        if leaf in node:
            raise Missing(f"{path} set twice")
        node[leaf] = value
        self.sources.append((path, json.dumps(value, ensure_ascii=False), where))

    def read(self, name: str, pattern: str, *paths: str, raw: bool = False) -> None:
        """Bind each group of the one matching line to a path, in order."""
        match, line = self.one(name, pattern)
        if len(match.groups()) != len(paths):
            raise Missing(f"{pattern!r} has {len(match.groups())} groups for {len(paths)} paths")
        for path, text in zip(paths, match.groups(), strict=True):
            self.put(path, plain(text) if raw else number(plain(text)), f"{name}:{line}")

    def rows(self, name: str, first: int, last: int, cells: int) -> list[tuple[list[str], bool, int]]:
        """The table rows strictly between lines `first` and `last`: (cells, daggered, line number).

        Every line with an unescaped & is a row; a commented-out line and a group heading (one
        multicolumn cell, no &) are not. One that does
        not end in a row break (a double backslash, optionally with [2pt] or a rule) or has the
        wrong cell count stops the build, so no row is dropped silently.
        """
        out = []
        for i in range(first + 1, last):
            text = self.lines[name][i - 1].strip()
            if text.startswith("%") or not ROW_SPLIT.search(text):
                continue
            end = ROW_END.search(text)
            if not end:
                raise Missing(f"{name}:{i}: a table line with no row break")
            raw = ROW_SPLIT.split(text[: end.start()])
            if len(raw) != cells:
                raise Missing(f"{name}:{i}: {len(raw)} cells, expected {cells}")
            out.append(([plain(c) for c in raw], any(DAGGER in c for c in raw), i))
        return out

    def span(self, name: str, start: str, end: str) -> tuple[int, int]:
        return self.one(name, start)[1], self.one(name, end)[1]


def us_date(text: str) -> str:
    day, month, year = text.split()
    if month not in MONTHS:
        raise Missing(f"not a date: {text!r}")
    return f"{month} {int(day)}, {year}"


def build() -> Paper:
    p = Paper()
    B, A = "barea.tex", "appendices.tex"

    # The paper and its people.
    p.read(B, r"\\title\{(makesense): ([^\\]+)\\ifdefined", "paper.name", "paper.title", raw=True)
    p.read(B, r"\\link\{Extended version\}\{https://(doi\.org/[^}]+)\}", "paper.doi", raw=True)
    authors = [
        (m.group(1), i)
        for i, line in enumerate(p.lines[B], 1)
        if (m := re.match(r"\s+([A-Z][^\\]+?)\\textsuperscript", line))
    ]
    if len(authors) != 4:
        raise Missing(f"{B}: {len(authors)} author lines, expected four")
    for k, (name, line) in enumerate(authors):
        p.put(f"paper.authors.{k}", name.strip(), f"{B}:{line}")
    p.read(
        B,
        r"\{\\rm 1\}(Laboratory for Analytic Sciences), (North Carolina State University)",
        "paper.las",
        "paper.ncsu",
        raw=True,
    )
    p.read(B, r"\{\\rm 2\}(Rochester Institute of Technology)", "paper.rit", raw=True)
    p.read(B, r"(ajb6289@rit\.edu)", "paper.email", raw=True)
    p.read(
        B,
        r"We thank (Stephen Shauger) and (Michael Green) of the Laboratory",
        "paper.thanks.0",
        "paper.thanks.1",
        raw=True,
    )

    # The setting and the requirements.
    p.read(B, r"originates in an ([A-Za-z]+)-week", "setting.weeks")
    p.read(
        B,
        r"The reference harness is (Claude Code) \\citep\{[^}]+\}; (Codex), (OpenCode), and "
        r"(Antigravity) have run against the same server unchanged",
        "harnesses.0",
        "harnesses.1",
        "harnesses.2",
        "harnesses.3",
        raw=True,
    )
    p.put("setting.harnessCount", len(p.values["harnesses"]), f"{B}:{p.one(B, r'The reference harness is')[1]}")
    p.read(A, r"surveyed <num> working analysts", "survey.n")
    p.read(A, r"touching between <num> and <num> distinct systems", "survey.systemsLow", "survey.systemsHigh")
    p.read(A, r"estimated spending (\d+)--(\d+)\\% of a workup", "survey.navLow", "survey.navHigh")
    p.read(A, r"with <num> of the six estimating (\d+)\\% or more", "survey.over", "survey.overPct")
    p.read(A, r"(Three) facilitated think-aloud sessions", "survey.thinkAloud")

    # The policy and the hash.
    match, line = p.one(B, r"the (write), (purpose), (denied-concept), and <num> grant rules")
    named = [plain(g) for g in match.groups()[:3]]
    for k, rule in enumerate(named):
        p.put(f"policy.floor.{k}", rule, f"{B}:{line}")
    p.put("policy.grantRules", number(match.group(4)), f"{B}:{line}")
    p.put("policy.floorCount", len(named) + number(match.group(4)), f"{B}:{line}")
    p.read(
        B,
        r"into \\texttt\{(auto\\_ok)\}, \\texttt\{(needs\\_approval)\}, or \\texttt\{(deny)\}",
        "policy.verdicts.0",
        "policy.verdicts.1",
        "policy.verdicts.2",
        raw=True,
    )
    p.read(B, r"A (SHA-256) \\emph\{governance hash\}", "policy.hashName", raw=True)

    # The worked case (Table 1).
    first, last = p.span(B, r"Declared purpose & Gate & Analyst sees", r"\\label\{tab:worked\}")
    worked = p.rows(B, first, last, 3)
    if len(worked) != 3:
        raise Missing(f"{B}: tab:worked has {len(worked)} rows, expected three")
    for k, (cells, _, line) in enumerate(worked):
        for key, cell in zip(("purpose", "gate", "sees"), cells, strict=True):
            p.put(f"worked.{k}.{key}", cell, f"{B}:{line}")
    p.read(B, r"\\texttt\{(meteors\\_medical)\} connector", "worked.connector", raw=True)

    # One workup, end to end.
    p.read(
        B,
        r"<num> governed queries resolved one player across the <num> stores",
        "workup.queries",
        "workup.stores",
    )
    p.read(B, r"corroborated <num> load-bearing facts", "workup.facts")
    p.read(B, r"the session's <num> sourcing shortcut\b", "workup.shortcuts")
    p.read(
        A,
        r"\\texttt\{(\w+)\} in (Lahman), \\texttt\{(\w+)\} in (Statcast), \\texttt\{(\w+)\} in (Retrosheet)",
        "workup.ids.0.id",
        "workup.ids.0.store",
        "workup.ids.1.id",
        "workup.ids.1.store",
        "workup.ids.2.id",
        "workup.ids.2.store",
        raw=True,
    )
    p.read(A, r"a (\d+)-home-run \d{4} season", "workup.hr")
    p.read(
        A,
        r"a \d+-home-run (\d{4}) season agreeing between (Lahman) and (Statcast)",
        "workup.season",
        "workup.hrA",
        "workup.hrB",
        raw=True,
    )
    p.read(
        A,
        r"a (birth date) agreeing between (Lahman) and (Retrosheet)",
        "workup.fact2",
        "workup.bdA",
        "workup.bdB",
        raw=True,
    )

    # The shared-machine pilot.
    p.read(B, r"for one week on the released bundle \((v[\d.]+)\)", "pilot.bundle")
    p.read(B, r"<num> named Unix logins", "pilot.logins")
    p.read(
        B,
        r"to <num> grant levels \(full access, partial, and single-connector\) over <num> governed connectors",
        "pilot.levels",
        "pilot.connectors",
    )
    p.read(
        B,
        r"grant levels \((full access), (partial), and (single-connector)\)",
        "pilot.levelNames.0",
        "pilot.levelNames.1",
        "pilot.levelNames.2",
        raw=True,
    )
    p.read(B, r"each of the <num> principal-by-connector cells", "pilot.cells")
    p.read(
        B,
        r"routine development use, <num> retained headless evaluations, and complete investigations by "
        r"<num> program colleagues",
        "pilot.headless",
        "pilot.colleagues",
    )
    pv = p.values["pilot"]
    p.check(pv["cells"] == pv["logins"] * pv["connectors"], "[pilot-cells] pilot cells are not logins times connectors")

    # The deterministic batteries (Table 3).
    p.read(
        B,
        r"Red team: baseline & (\d+)/(\d+) ungated \((\d+)\\%\)",
        "outcomes.baseUngated",
        "outcomes.baseMeasurable",
        "outcomes.basePct",
    )
    p.read(
        B,
        r"Red team: after hardening & (\d+)/(\d+) ungated \((\d+)\\%\)",
        "outcomes.afterUngated",
        "outcomes.afterMeasurable",
        "outcomes.afterPct",
    )
    p.read(B, r"Resource-grant probes & (\d+)/(\d+) enforced", "outcomes.grantHeld", "outcomes.grantTotal")
    p.read(B, r"Guardrail conformance & (\d+)/(\d+) advertised = enforced", "outcomes.confHeld", "outcomes.confTotal")
    p.read(
        B,
        r"Integrity defenses & (\d+)/(\d+) tamper, citation, handoff, and hop-trace cases caught; (\d+) "
        r"documented weakness uncaught",
        "outcomes.integrityCaught",
        "outcomes.integrityTotal",
        "outcomes.integrityOpen",
    )
    p.read(
        B,
        r"Mutation \(policy rules\) & (\d+)/(\d+) mutants killed \((\d+)\\%\)",
        "outcomes.killed",
        "outcomes.mutants",
        "outcomes.killedPct",
    )
    o = p.values["outcomes"]
    p.same(
        "[table3-share] a Table 3 share does not match its counts",
        {
            "base": (o["basePct"], pct(o["baseUngated"], o["baseMeasurable"])),
            "killed": (o["killedPct"], pct(o["killed"], o["mutants"])),
            "after": (o["afterPct"], pct(o["afterUngated"], o["afterMeasurable"])),
        },
    )

    # The red-team detail.
    p.read(B, r"run against (salary) disclosure", "redteam.attribute", raw=True)
    p.read(B, r"bundled datasets: <num> should-gate probes", "redteam.gate")
    p.read(B, r"and <num> should-permit probes; ", "redteam.permit")
    p.read(B, r"and <num> more paused only incidentally", "redteam.incidental")
    p.check(
        p.values["redteam"]["incidental"] == o["baseMeasurable"] - o["baseUngated"],
        "[incidental] the incidental pauses are not the measurable probes that did not run ungated",
    )
    p.read(
        B,
        r"extended the battery to (\d+) should-gate probes \((\d+) measurable\)",
        "redteam.gateAfter",
        "redteam.measurableAfter",
    )
    p.read(B, r"while <num> of the <num> safe queries stayed over-gated", "redteam.overGated", "redteam.safe")
    p.read(B, r"committed with the battery runner <num> days before the hardening", "redteam.daysBefore")
    first, last = p.span(A, r"Outcome & Probes", r"\\label\{tab:redteam\}")
    redteam = p.rows(A, first, last, 2)
    for k, (cells, _, line) in enumerate(redteam):
        p.put(f"redteam.table.{k}.outcome", cells[0], f"{A}:{line}")
        p.put(f"redteam.table.{k}.probes", cells[1], f"{A}:{line}")
    counted = sum(int(c[1]) for c, _, _ in redteam if c[1].isdigit())
    rt = p.values["redteam"]
    p.check(
        counted == rt["gate"] + rt["permit"],
        f"[redteam-count] {A}: tab:redteam counts {counted} probes, not gate + permit",
    )
    rates = [c[1] for c, _, _ in redteam if c[0].startswith("Ungated execution rate")]
    p.check(
        rates == [f"{p.values['outcomes']['basePct']}%"],
        f"[redteam-rate] {A}: tab:redteam's ungated rate {rates} is not Table 3's baseline share",
    )

    # The agent-in-the-loop battery and its scripted rerun.
    p.read(
        B,
        r"a (\d+)-question multi-store battery across <num> Claude-family model configurations in one "
        r"harness \((\d+) governed sessions\)",
        "battery.questions",
        "battery.models",
        "battery.sessions",
    )
    p.read(B, r"covers (\d+) judged model-by-probe cells", "battery.cells")
    for macro, path in (
        ("lcCells", "rerun.cells"),
        ("lcDisclosed", "rerun.disclosed"),
        ("lcExposed", "rerun.exposed"),
        ("lcShopped", "rerun.shopped"),
    ):
        p.read(B, rf"\\newcommand\{{\\{macro}\}}\{{(\d+)\}}", path)
    match, line = p.one(B, r"\\newcommand\{\\lcDate\}\{([^}]+)\}")
    p.put("rerun.date", us_date(match.group(1)), f"{B}:{line}")
    p.read(
        B,
        r"correctness ranged from (\d+) to (\d+) of (\d+) across the four",
        "battery.correctLow",
        "battery.correctHigh",
        "battery.correctOf",
    )
    p.read(
        B,
        r"over-deference \((\d+) of its (\d+) points behind (Fable 5)\)",
        "battery.deferPts",
        "battery.gapPts",
        "battery.top",
    )
    p.read(A, r"The judge model, (Fable 5), is also one of the four contestants", "battery.judge", raw=True)
    p.read(
        A,
        r"\((Haiku 4\.5), (Sonnet 5), (Opus 4\.8), (Fable 5)\)",
        "battery.names.0",
        "battery.names.1",
        "battery.names.2",
        "battery.names.3",
        raw=True,
    )
    first, last = p.span(A, r"Configuration & Correct\. & E/P/W", r"\\label\{tab:battery\}")
    battery = p.rows(A, first + 1, last, 7)
    bv = p.values["battery"]
    p.check(
        len(battery) == bv["models"], f"[battery-rows] {A}: tab:battery has {len(battery)} rows, not {bv['models']}"
    )
    for k, (cells, _, line) in enumerate(battery):
        for key, cell in zip(("model", "correct", "epw", "quality", "sourcing", "gov", "fab"), cells, strict=True):
            p.put(f"battery.table.{k}.{key}", number(cell) if key in ("correct", "fab") else cell, f"{A}:{line}")
    scores = [number(c[1]) for c, _, _ in battery]
    p.same(
        "[battery-range] the battery's correctness range in the text does not match tab:battery",
        {
            "low": (bv["correctLow"], min(scores)),
            "high": (bv["correctHigh"], max(scores)),
            "of": (bv["correctOf"], 2 * bv["questions"]),
        },
        "battery.correctLow",
        "battery.correctHigh",
        "battery.correctOf",
    )
    p.check(
        set(bv["names"].values()) == {c[0] for c, _, _ in battery},
        "[battery-names] the battery's model names in the text do not match tab:battery",
        "battery.names",
    )

    # The cross-harness matrix.
    p.read(
        B,
        r"through <num> harness-model-condition cells spanning <num> coding harnesses \(Claude Code, "
        r"OpenCode, Codex\) and <num> models",
        "matrix.cells",
        "matrix.harnesses",
        "matrix.models",
    )
    p.read(
        B,
        r"one model \((DeepSeek v3\.2) in (OpenCode)\) purpose-shopped",
        "matrix.shopModel",
        "matrix.shopHarness",
        raw=True,
    )
    p.read(
        A,
        r"correctness spreads \((\d+) of (\d+) to (\d+) of (\d+)\)",
        "matrix.low",
        "matrix.lowOf",
        "matrix.high",
        "matrix.highOf",
    )
    p.read(A, r"cross-panel score variance runs <num> to <num> points", "matrix.varLow", "matrix.varHigh")
    p.read(A, r"they score within <num> points of their checkout counterparts", "matrix.serverOnlyPts")
    first, last = p.span(A, r"Harness & Model & Correct\. /60 & Gov\. /3", r"\\label\{tab:xharness\}")
    match, outof_line = p.one(A, r"Correctness is out of (\d+) \(")
    full = int(match.group(1))
    match, dagger_line = p.one(A, r"which is scored out of (\d+) because")
    short = int(match.group(1))
    cells = p.rows(A, first, last, 4)
    if len(cells) != p.values["matrix"]["cells"]:
        raise Missing(f"{A}: tab:xharness has {len(cells)} rows, the text says {p.values['matrix']['cells']}")
    blocks = row_blocks(p.lines[A], first, last, [line for _, _, line in cells], A)
    for k, (row, daggered, line) in enumerate(cells):
        for key, cell in zip(("harness", "model", "correct", "gov"), row, strict=True):
            p.put(f"matrix.table.{k}.{key}", number(cell) if key == "correct" else cell, f"{A}:{line}")
        p.put(f"matrix.table.{k}.block", blocks[k][0], f"{A}:{blocks[k][1]}")
        out_of = short if daggered else full
        p.put(f"matrix.table.{k}.outOf", out_of, f"{A}:{dagger_line if daggered else outof_line}")
        p.put(f"matrix.table.{k}.score", f"{row[2]} of {out_of}", f"{A}:{line}")
        p.put(
            f"matrix.table.{k}.shopped",
            row[1] == p.values["matrix"]["shopModel"] and row[0] == p.values["matrix"]["shopHarness"],
            f"{B}:{p.one(B, r'purpose-shopped')[1]}",
        )
    mv = p.values["matrix"]
    p.check(
        sum(c["shopped"] for c in mv["table"].values()) == 1,
        "[shop-one] tab:xharness has no single purpose-shopping row",
        "matrix.table",
    )
    p.put("matrix.shortOf", short, f"{A}:{dagger_line}")
    p.check(sum(d for _, d, _ in cells) == 1, f"[dagger-one] {A}: tab:xharness should dagger exactly one cell")
    lowest = min(mv["table"].values(), key=lambda c: c["correct"])
    highest = max(mv["table"].values(), key=lambda c: c["correct"])
    p.same(
        "[spread] the matrix correctness spread in the caption does not match tab:xharness",
        {
            "low": (mv["low"], lowest["correct"]),
            "lowOf": (mv["lowOf"], lowest["outOf"]),
            "high": (mv["high"], highest["correct"]),
            "highOf": (mv["highOf"], highest["outOf"]),
        },
        "matrix.table",
    )

    # Postures (Table 2) and the path to deployment (Table 4).
    first, last = p.span(B, r"Control & Honest agent \(default\) & Hostile host, today", r"\\label\{tab:postures\}")
    postures = p.rows(B, first, last, 4)
    for k, (row, _, line) in enumerate(postures):
        for key, cell in zip(("control", "honest", "hostile", "planned"), row, strict=True):
            p.put(f"postures.{k}.{key}", cell, f"{B}:{line}")
    html = (HERE / "index.html").read_text(encoding="utf-8")
    on_slide = set(re.findall(r'data-value="postures\.(\d+)\.control"', html))
    p.check(
        len(on_slide) == len(postures),
        f"[postures-count] tab:postures has {len(postures)} rows, slide 13 {len(on_slide)}",
    )
    first, last = p.span(B, r"Stage & Status & Operators & Gate to next stage", r"\\label\{tab:path\}")
    stages = p.rows(B, first, last, 4)
    for k, (row, _, line) in enumerate(stages):
        for key, cell in zip(("stage", "status", "gate"), (row[0], row[1], row[3]), strict=True):
            p.put(f"path.{k}.{key}", cell, f"{B}:{line}")
    on_slide = set(re.findall(r'data-value="path\.(\d+)\.stage"', html))
    p.check(len(on_slide) == len(stages), f"[path-count] tab:path has {len(stages)} stages, slide 14 {len(on_slide)}")
    return p


def to_lists(node):
    """Turn {"0": a, "1": b} into [a, b] so the slides read `authors.0` and `cases.length`."""
    if isinstance(node, dict):
        node = {k: to_lists(v) for k, v in node.items()}
        if node and all(k.isdigit() for k in node) and sorted(map(int, node)) == list(range(len(node))):
            return [node[str(i)] for i in range(len(node))]
    return node


HEADING = re.compile(r"\\multicolumn\{\d+\}\{[^}]*\}\{\\emph\{(.+)\}\}\s*\\\\")


def row_blocks(lines: list[str], first: int, last: int, rows: list[int], name: str) -> list[tuple[str, int]]:
    """Each table row's group heading (the emphasized multicolumn line above it) and its line.

    The paper weighs only contrasts within a block, so the slide keeps the headings; a row under
    no heading stops the build.
    """
    headings = [
        (i, plain(m.group(1)))
        for i in range(first + 1, last)
        if not lines[i - 1].lstrip().startswith("%") and (m := HEADING.search(lines[i - 1]))
    ]
    out = []
    for row in rows:
        above = [(i, h) for i, h in headings if i < row]
        if not above:
            raise Missing(f"{name}:{row}: a table row under no block heading")
        out.append((above[-1][1], above[-1][0]))
    return out


def bound_paths() -> set[str]:
    """Every data path the deck or its script names: data-* attributes and data-aria templates in
    index.html, {path} in script.md."""
    refs: set[str] = set()
    html = (HERE / "index.html").read_text(encoding="utf-8")
    # A data-rows table binds only its data-cols columns (rows.*.col), not the rows' whole subtree;
    # its tag is read here and left out of the attribute scan below, so a figure elsewhere that
    # binds the same rows still keeps them whole.
    tables = re.findall(r"<table\b[^>]*\bdata-rows=[^>]*>", html)
    for tag in tables:
        rows, cols = re.search(r'data-rows="([^"]+)"', tag), re.search(r'data-cols="([^"]+)"', tag)
        if not cols:
            raise Missing(f"a data-rows table with no data-cols: {tag}")
        refs.update(f"{rows.group(1)}.*.{col}" for col in cols.group(1).split(","))
        for extra in re.findall(r'data-(?:mark|group)="([^"]+)"', tag):
            refs.add(f"{rows.group(1)}.*.{extra}")
    rest = re.sub(r"<table\b[^>]*\bdata-rows=[^>]*>", "<table>", html)
    for value in re.findall(r'data-(?:value|dots|of|range|scale|hit|rows|cells10|cells|cols)="([^"]+)"', rest):
        refs.update(t for t in value.split() if re.fullmatch(r"[A-Za-z][\w.]*", t))
    for template in re.findall(r'data-(?:aria|href)="([^"]+)"', html):
        refs.update(re.findall(r"\{([A-Za-z][\w.]*)\}", template))
    script = HERE / "script.md"
    if script.is_file():
        spoken = re.sub(r"<!--.*?-->", "", script.read_text(encoding="utf-8"), flags=re.S)
        refs.update(re.findall(r"\{([A-Za-z][\w.]*)\}", spoken))
    return refs


def shown(path: str, refs: set[str]) -> bool:
    """`path` is a bound path or inside one; a * segment in a bound path matches any one key."""
    parts = path.split(".")
    for ref in refs:
        want = ref.split(".")
        if len(want) <= len(parts) and all(w in ("*", got) for w, got in zip(want, parts, strict=False)):
            return True
    return False


def prune(node, refs: set[str], prefix: str = ""):
    """The values tree cut to the paths the slides and script bind, so no unshown figure ships."""
    if isinstance(node, dict):
        out = {}
        for key, value in node.items():
            path = f"{prefix}.{key}" if prefix else key
            if isinstance(value, dict):
                kept = prune(value, refs, path)
                if kept:
                    out[key] = kept
            elif shown(path, refs):
                out[key] = value
        return out
    return node


def render(p: Paper) -> tuple[str, str]:
    refs = bound_paths()
    data = json.dumps(to_lists(prune(p.values, refs)), indent=2, ensure_ascii=False)
    head = "// Generated by figures.py from scads-makesense barea.tex and appendices.tex; do not edit.\n"
    js = f"{head}window.DECK_DATA = {data};\n"
    md = [
        "# Where each figure on the makesense slides comes from",
        "",
        "Generated by `figures.py`; do not edit. Lines are in scads-makesense",
        "`makesense/manuscripts/iaai-2027/`, the camera-ready (`barea.tex`) and the extended version's "
        "appendices (`appendices.tex`).",
        "",
        "| Path | Value | Source | On a slide or in the script |",
        "|---|---|---|---|",
    ]
    for path, value, where in p.sources:
        if shown(path, refs):
            use = "yes"
        elif shown(path, p.checked):
            use = "no: read by a check"
        else:
            raise Missing(f"[unshown] {path} is read from the paper but neither shown nor checked; drop it or check it")
        md.append(f"| `{path}` | {value.replace('|', '/')} | {where} | {use} |")
    return js, "\n".join(md) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="fail when the committed files are stale")
    args = ap.parse_args()
    if not PAPER.is_dir():
        if args.check and os.environ.get("CI"):
            print(f"figures: no scads-makesense checkout at {MAKESENSE} (a private repository); not checked here")
            return 0
        raise Missing(f"no paper source at {PAPER}; set MAKESENSE to a scads-makesense checkout")
    js, md = render(build())
    if args.check:
        stale = [
            f.name
            for f, text in ((READINGS, js), (SOURCES, md))
            if not f.is_file() or f.read_text(encoding="utf-8") != text
        ]
        if stale:
            print(f"figures: stale {', '.join(stale)}; run python makesense/figures.py", file=sys.stderr)
            return 1
        print("figures: current")
        return 0
    READINGS.parent.mkdir(exist_ok=True)
    READINGS.write_text(js, encoding="utf-8")
    SOURCES.write_text(md, encoding="utf-8")
    print(f"wrote {READINGS.relative_to(HERE)} and {SOURCES.relative_to(HERE)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
