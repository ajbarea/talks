# makesense at IAAI-27: talk notes

The oral talk for "makesense: Governed Agentic Sensemaking over Heterogeneous Data Stores for Intelligence Analysis", IAAI-27 Emerging Applications of AI, Montréal, February 18 to 20, 2027. Presenters: AJ Barea and Benjamin K. Johnson.

## The slot

The talk is written for **15 minutes plus 5 minutes of questions**. That is an assumption: on December 2, 3 and 4, 2026, the IAAI-27 call, the AAAI-27 attendance page and the AAAI-27 main page published no presenter instructions, slide template or minute allocation, only that one author must register and present in person. AAAI-27 runs February 16 to 23, 2027, in Montréal. Re-check https://aaai.org/conference/aaai/aaai-27/ when the program is posted, and change `CAP_MINUTES["makesense"]` in `scripts/script_length.py` and the script if the slot differs. The script reads at about 13.7 minutes at 140 words a minute (`make script-length`).

## Who presents what

AJ and Ben settle the split between themselves; the slides carry no speaker names. The talk falls into two halves at the outline's parts (why and how it works, slides 1 to 9; what held under test and what is still open, slides 10 to 14), and the script says "we" throughout, so either presenter can read any section.

## Where the numbers come from

Every number and table cell on the slides and in `script.md` comes from the camera-ready `barea.tex` and the extended version's `appendices.tex` in scads-makesense (`makesense/manuscripts/iaai-2027/`). `figures.py` reads them, failing on any pattern that does not match exactly one line, and writes `data/readings.js`; `data/SOURCES.md` lists each value with its file and line.

    python3 makesense/figures.py           # regenerate
    python3 makesense/figures.py --check   # fails when stale

scads-makesense is private, so CI has no checkout and skips this check; run it locally after any change to the paper or the slides. The extended version is public at https://doi.org/10.5281/zenodo.24537544.

## Editing with a co-presenter

`make editable TALK=makesense OUT=/tmp/makesense.pptx` writes a .pptx whose text, tables and figures stay editable (the architecture figure in its final state), with each slide's script section in its speaker notes. Imported into Google Slides it gives co-presenters a copy to split and comment on; edits made there come back to `index.html` and `script.md` by hand.

## Before Montréal

The slides need LAS pre-publication review before they are presented, so the reviewed slides are the presented ones. LAS approved them on December 17, 2026 ([#214](https://github.com/ajbarea/talks/pull/214)).

## Rehearsal

`make tts TALK=makesense` writes `talk.mp3`, `talk.vtt` and `spoken_script.txt` into this folder (not committed); move them out of the repo after listening.
