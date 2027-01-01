<!-- budget: 900 words -->
# Why More Rules Can Make Your AI Agent Worse (Short, as delivered)

Produced on 2026-12-13 (made public 2026-12-15) from [script.md](script.md) (`--version Short`) using the Antigravity harness + Gemini 4 Hydrogen, driving Playwright MCP against Google Vids (`Video 02 - Context Rot Short`, subsequently deleted per request) and `graphe:vids` scripts. Uploaded Unlisted to `@AJBarea` at <https://youtube.com/shorts/YWx3sM2AOnU> (`sha256: cb5a8a0aa518ffe6c549bf0371755ae04c606a3c0964d8fb0322345d1058a117`); local Windows and WSL video copies deleted after upload.

- **Cut:** `39.96 s`, vertical `1080x1920`, `24 fps`, five avatar clips (`s1-take1`, `s2-take1`, `s3-take3`, `s4-take1`, `s5-take2`), trimmed with [cut.json](cut.json) by `graphe:vids` `cut.py`. Join silence gaps measure `0.16 s`, `0.31 s`, `0.24 s`, and `0.21 s`.
- **Retakes & continuity:**
  - `s1-take1`, `s2-take1`: passed on take 1 (`118 WPM` and `146 WPM`).
  - `s3-take3`: replaced `s3-take1` (off-camera gaze, 2 s dead lead-in, splayed-hand pause) and `s3-take2` (rushed at `262 WPM` followed by gibberish at `6.88 s`). `s3-take3` used `s3-last.png` for whiteboard continuity and delivered `176 WPM` with direct eye contact.
  - `s4-take1`: kept after testing `s4-take2`. `s4-take1` pulls a physical book from off-frame left (`"mimes pulling a book off a shelf"`), delivers `173 WPM` (`small.en` hears `evals` cleanly), and uses a `1.063x -> 1x` punch-in move (`2.00 s -> 3.50 s`) locking `s3 -> s4` face framing (`475 px` vs `472 px`). `s4-take2` (empty-hand miming of an invisible book) looked awkward without a prop and was discarded.
  - `s5-take2`: replaced `s5-take1` (whose prompt was truncated by `keyboard.type()`, causing an ad-lib). `s5-take2` used `s2-last.png` for tidy-desk continuity and `keyboard.insertText()`.
- **Overlays, drawn locally** in [overlay-spec.json](overlay-spec.json) using `UbuntuSans.ttf` (`y=1220` captions, clear of the bottom `600 px` Shorts UI zone):
  - `s1`: `50 rules` pill, `Rule 47:` and `Rule 12:` sticky notes, `CONFLICT` stamp slam.
  - `s2`: `1 -> 50 rules` counter, `Chroma 2025  ·  18 models` pill, 20-cell meter filling `0.15 -> 1.0` across *"the longer the input"* and shattering at `7.60 s` before `less reliable` pops into place.
  - `s3`: `Give each rule a home`, `1. Principles  ·  always read`, `2. Hooks & gates  ·  must hold` (`max_words: 6` keeps `"So give each rule a home."` on one card).
  - `s4`: `3. Reference files  ·  on demand`, `4. Evals  ·  did it help?`, `0 -> 10 / 10 evals` counter.
  - `s5`: `Which rule breaks most?` sticky note and `Comment below` pill.
- **Song & mix:** Full (`2:48`) instrumental track from Vids' Music panel (`Lyria 3.5`), verified instrumental by `small.en` (`vad_filter=True`, zero speech; `base.en` hallucinated `' You'` with `no_speech_prob=0.69`). Mixed `25 LU` under dialogue (`-17.2 LUFS` dialogue, `-26.3 dB` to `-42.2 LUFS` song); final measures `-14.4 LUFS` integrated, `-1.3 dBFS` true peak.
- **Transcript gate:** `final.mp4` passed `transcript_gate.py` (`101/101` words heard word-for-word with `--alias "chromatested=Chroma tested" --alias evols=evals --alias evils=evals`; `small.en` verified `evals` on the raw take).
- **Friction log:** [friction-12-13.md](friction-12-13.md).
- **YouTube:** uploaded **Unlisted** at <https://youtube.com/shorts/YWx3sM2AOnU> (`UCn2xGKkcyvjeoh4k_lW3QOw`, `@AJBarea`), category `Science & Technology`, Related video linked to Video 09 (*I Fire My AI Manager Every Few Hours (On Purpose)*), not made for kids, **Altered or synthetic content: Yes**, no paid promotion, 12 tags added, 4 hashtags (`#Shorts #AIagents #ContextRot #ClaudeCode`), sources listed one per line, hook line `107` chars (`<= 150`), and pinned comment posted and pinned by `@AJBarea`. `make videos-verify ID=YWx3sM2AOnU AI=1` reports `PASS` on `description`, `chapters`, and `AI label` (only `thumbnail` remains `auto frame 2`, expected before a phone-app custom frame).

## Audience, read on day 6

From YouTube Studio on 21 Dec 2026, about 2:35 PM, since publication.

| Views | Engaged views | Average view duration | Stayed to watch (feed) | Likes | Comments | Subscribers gained |
|---|---|---|---|---|---|---|
| 125 | 78 | 0:23 of 0:40 (58%) | 69.6% | 1 | 1, not opened | 0 |

The 7-day mark is 22 Dec, 8:06 AM.
