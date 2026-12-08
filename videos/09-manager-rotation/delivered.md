<!-- budget: 450 words -->
# I Fire My AI Manager Every Few Hours (as delivered)

What the published Short says and shows. It was made on 2026-12-07 from [script.md](script.md) and uploaded Unlisted: <https://youtube.com/shorts/v0u94nUWJe8>. This file is a record, not a recording script, so the script lint skips it.

- **Cut:** 42.2 s, vertical 1080x1920, four avatar clips (S1 take 2, S2 to S4 take 1), each trimmed of its silent intro and ending. S1 take 1 was dropped for saying "because, because".
- **Spoken lines:** word for word as in the script. A faster-whisper pass over the final mix hears all 98 words once its spelling 'Heff' is read as Heph (graphe:vids `transcript_gate.py --alias heff=Heph`).
- **Ingredients:** S1's last frame for S2 and S3, a rendered 'START HERE' sticky note for S3 and S4, so the note on the monitor reads cleanly.
- **Overlays, drawn locally** instead of the Vids text captions the script planned: a FIRED stamp and a name tag (S1), a context meter that fills and crumbles under 'context window' and 'context rot' (S2), a token counter to 300,000 and the START HERE note (S3), 'fresh Heph' and a question note whose words appear as they are said (S4), plus word-by-word captions with the current word in yellow. The captions sit centred at y 1290, reaching 19 px into the bottom 600 px the Shorts title covers.
- **Song:** an instrumental from the Vids Music panel (take 2; take 1 was lost because it was never inserted), no speech in it by a voice-filtered whisper pass. Mixed about 27 LU under the dialogue; the final measures -14.7 LUFS. At about 5 dB louder the song masked 'context rot' for whisper.
- **YouTube:** title, description and pinned comment as in the script; not made for kids; AI use: Yes; no paid promotion; copyright checks found no issues.

## Tools

The overlays are [overlay-spec.json](overlay-spec.json), rendered by techne graphe:vids `overlay.py` (put Inter.ttf and PermanentMarker-Regular.ttf in a `font/` folder beside it); that spec reproduces 105 of 171 sampled frames of the shipped overlays pixel for pixel. `tools/note.py` draws the 'START HERE' sticky-note ingredient. The session's other one-off scripts were folded into graphe:vids and removed here: `transcript_gate.py` (word stamps and take and final-mix checks) and `assemble.py` (bounded composite and measured mix), with the lessons in its references ([techne#536](https://github.com/ajbarea/techne/pull/536)). The friction log is [friction-12-07.md](friction-12-07.md).
