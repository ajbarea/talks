# talks

AJ Barea's research talks as web decks (reveal.js), one folder per talk, published to https://ajbarea.github.io/talks/. Humans start with [README.md](README.md), which covers the layout, adding a talk, motion and checks.

## Commands

`make help` lists every target; `make setup` installs the dev tools. `make tts TALK=<name>` generates rehearsal audio narration (`talk.mp3` and `talk.vtt`), supporting local keryx synthesis or edge-tts with transition chimes and synced WebVTT captions. Before a PR run `make check`, which is everything CI runs (lint, the workflow checks, tests, figures, QR codes, the slide gates, exports and the site) and drives Chromium. It reads `SLIDES` (the `graphe:slides` script, default `../techne/...`, also found from a worktree), `SPHRAGIS` (default `../sphragis`) and `QFL` (default `../csci739-qfl-privacy`); from a worktree under `.claude/worktrees/`, set the last two to the real checkouts, or the figure tests skip and `make figures-check` fails.

## Rules

- Work in a git worktree on a branch and open a pull request.
- Never commit `COMMITS.md` (a local scratchpad), `_site/` or `_exports/`; the `.pptx`, `.pdf` and preview exports are built in CI.
- A talk whose figures come from research artifacts has a `figures.py` that writes them into its `data/` (`federated-agents`, from sphragis; `qfl-privacy`, from csci739-qfl-privacy; `makesense`, from the private scads-makesense paper source, set `MAKESENSE`, default `../scads-makesense`); no figure is typed by hand. CI cannot read scads-makesense, so there `makesense/figures.py --check` skips and `tests/test_makesense_figures.py` checks the reader and that every bound path is in the committed data; run the check locally after a paper or slide change. `make figures` regenerates them and `make figures-check` fails on stale ones.
- `vendor/reveal/` is reveal.js (version in `vendor/reveal/VERSION`), shared by every talk; changes go in `shared/` or the talk's own `deck.css`.
- Each talk's QR codes are generated into its `index.html`: `make qr` rewrites them and `make qr-check` fails on stale ones. A passing run on `main` publishes the site.
- Shared behaviour and base styles live in `shared/`; a talk's own `deck.css` holds only what is particular to it.
- Each talk needs a `<title>` and a `<meta name="description">`; the index page lists the talk by them.
- A talk's full spoken script is its `script.md`, one section per talk slide; the slides' speaker notes are three short prompts. The script has a length cap (`CAP_MINUTES` in `scripts/script_length.py`); `make script-length` reports it and checks the sections against the slides.
- `shared/deck.css` holds the base styles and default tokens; each talk's own `deck.css` sets its look by overriding those tokens (`--ours`, `--risk`, `--fix`, `--neutral` and their variants) and adding its title and closing rules, so the talks can differ. Every token a shared style reads must resolve in each talk.
- The slide gates and renders expect DejaVu text on Linux; `make fonts` checks it.
- A video script in `videos/` follows `videos/vids-rules.md`; `make videos-check` lints it and every upload `description.txt`, and `make test` runs the same lints. After an upload, `make videos-verify ID=...` checks the public page.

## State

`IMPL.md` holds the current slice and points to the rest of the open work. A talk's own notes are in its folder's `README.md`, where it has one.
