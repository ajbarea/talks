# AWARE-AI Winter Symposium: midpoint talk

AJ's 5-minute trainee midpoint talk, Tuesday, January 12, 2027 (2 minutes of Q&A after; the organizers cut speakers off at 5:00). Every trainee's slides live in one shared Google Slides deck, so this talk has no web deck. Instead, `build.py` makes AJ's six slides as a .pptx on that deck's own template, to import into his slot.

| File | Holds |
|---|---|
| `build.py` | Builds the six slides: the title slide on AJ's slot from the template, then five content slides with native, editable figures |
| `script.md` | What AJ says on each slide; `build.py` fills in its figures and checks it against the slides and the time budget |

## Build

1. In the shared deck, choose File > Download > Microsoft PowerPoint (.pptx). Save it under `_exports/`, which git ignores, because it holds the whole cohort's slides. A past build also works as the template: the build finds its title slide by AJ's name and advisor line in one box, and redraws it.
2. Run `SPHRAGIS=<sphragis checkout> uv run aware-ai-midpoint-2027/build.py _exports/symposium.pptx _exports/aware-ai-midpoint-2027`. `SPHRAGIS` defaults to a sibling of the talks repository, which a worktree under `.claude/worktrees/` does not have.

The build writes `aware-ai-midpoint-2027.pptx` and `script.md`, with the figures filled in, and prints each slide's words and seconds at 140 words a minute. It fails if the script's sections do not match the slide titles, if the script runs past 4.5 minutes, or if the sphragis artifacts no longer read the way slide 4 says.

The numbers on the slides come from `federated-agents/data/readings.js`, which that talk's `figures.py` generates from the sphragis artifacts. Slide 4's verdict for each organization (does the add-on trained on its own projects beat its sibling, on development data) is read from the sphragis development pilots at their primary level, and `DEV_CLAIM` in `build.py` holds what the slide and script say. None is typed by hand.

## Put the slides in the shared deck

1. In the shared deck, select AJ's "Please delete this slide" placeholder.
2. Choose File > Import slides > Upload, pick the built .pptx, and select all six slides. Leave "Keep original theme" unticked, so the slides take the deck's own theme.
3. Delete the old "AJ Barea" slide and the placeholder, or, on a later import, the six slides imported before. The new slides replace them.

Then clear the speaker notes from the six imported slides: the shared deck carries none, and the prompts stay in the built .pptx and `script.md`.

Import them by January 6, 2027. Touch no other slide: the title slide, the other trainees' slots and the theme belong to the organizers and the cohort.

## Refresh in January

The slides follow the research plan as it stood on December 16, 2026. Before the talk:

- Slide 6: if the talk date moves, change `TALK_DAY` in `build.py`; the "Today" marker and the filled dots follow.
- Slide 1: if a final title is chosen, put it in `TALK` in `build.py` and in the script's first heading.
- Slide 5: add anything new from December and January, and its line in the script.

## Look

The slides keep the template's look: white, black Arial text. One accent colour, the Federated Agents deck's navy (`federated-agents/deck.css`, `--label`), ties them to that talk. Each slide has a claim title and one figure, built from shapes rather than pictures, so it stays sharp on a projector and editable in Google Slides. The title slide sets the talk's title largest (40 pt, in the slide's title placeholder), with AJ's name, program and advisor smaller beneath, and the block centred so no band above or below it passes a quarter of the slide. Titles are 28 pt and body text 18 to 22 pt on the 10-inch canvas (16 pt only for footnotes), and each slide's body runs from under its title to the foot, so no slide ends in an empty band.

<!-- research(2026-11): five-minute talks teach one new idea (Carroll, Discover "How to Write a 5 Minute Talk");
     assertion-evidence slides (Alley; Harvard Catalyst slide guide); feedback criteria from the symposium form.
     research(2026-12): body text 24 pt on a 13.33 in slide, 18 pt the floor for shared or Zoom slides (NYC MOPD
     accessible slidedecks guide; Waterloo); a pre-registered study's talk states plainly what is done and what is
     not yet collected (Brouwers et al. 2020, prereg posters). -->
