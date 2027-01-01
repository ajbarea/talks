<!-- budget: 1050 words -->
# I Fire My AI Manager Every Few Hours (as delivered)

What the Short says and shows. Sections run oldest first: v2 was the first upload, v3 the recut below and the public one. It was made on 2026-12-07 from [script.md](script.md) and uploaded Unlisted: <https://youtube.com/shorts/v0u94nUWJe8>. This file is a record, not a recording script, so the script lint skips it.

- **Cut:** 42.2 s, vertical 1080x1920, four avatar clips (S1 take 2, S2 to S4 take 1), each trimmed of its silent intro and ending. S1 take 1 was dropped for saying "because, because".
- **Spoken lines:** word for word as in the script. A faster-whisper pass over the final mix hears all 98 words once its spelling 'Heff' is read as Heph (graphe:vids `transcript_gate.py --alias heff=Heph`).
- **Ingredients:** S1's last frame for S2 and S3, a rendered 'START HERE' sticky note for S3 and S4, so the note on the monitor reads cleanly.
- **Overlays, drawn locally** instead of the Vids text captions the script planned: a FIRED stamp and a name tag (S1), a context meter that fills and crumbles under 'context window' and 'context rot' (S2), a token counter to 300,000 and the START HERE note (S3), 'fresh Heph' and a question note whose words appear as they are said (S4), plus word-by-word captions with the current word in yellow. The captions sit centred at y 1290, reaching 19 px into the bottom 600 px the Shorts title covers.
- **Song:** an instrumental from the Vids Music panel (take 2; take 1 was lost because it was never inserted), no speech in it by a voice-filtered whisper pass. Mixed about 27 LU under the dialogue; the final measures -14.7 LUFS. At about 5 dB louder the song masked 'context rot' for whisper.
- **YouTube:** title, description and pinned comment as in [the script at eaeb2c8](https://github.com/ajbarea/talks/blob/eaeb2c8/videos/09-manager-rotation/script.md); not made for kids; AI use: Yes; no paid promotion; copyright checks found no issues.

## Tools

The v2 overlays are [overlay-spec.json at eaeb2c8](https://github.com/ajbarea/talks/blob/eaeb2c8/videos/09-manager-rotation/overlay-spec.json), rendered by techne graphe:vids `overlay.py` (put Inter.ttf and PermanentMarker-Regular.ttf in a `font/` folder beside it); that spec reproduces 105 of 171 sampled frames of the shipped overlays pixel for pixel. `tools/note.py` draws the 'START HERE' sticky-note ingredient. The session's other one-off scripts were folded into graphe:vids and removed here: `transcript_gate.py` (word stamps and take and final-mix checks) and `assemble.py` (bounded composite and measured mix), with the lessons in its references ([techne#536](https://github.com/ajbarea/techne/pull/536)). The friction log is [friction-12-07.md](friction-12-07.md).

## v3 recut (2026-12-08)

AJ found the cut after 'context rot' awkward. v3 keeps every word and every overlay and tightens the joins. It is public at <https://youtube.com/shorts/8EvrNIcpXJ4> (2026-12-08), with the description opening "My AI manager, Heph (short for Hephaestus), runs a team of AI coding agents", so viewers learn who Heph is; script.md carries that text and lists Heph and START HERE on its Names line.

| Join | v2 silence | v3 silence | What fills it in v3 |
|---|---|---|---|
| S1 to S2 | 2.33 s | 1.62 s | the temple tap under 'head: FULL' |
| S2 to S3 | 1.81 s, 1.04 s of it a still face | 0.44 s | nothing: a sentence pause |
| S3 to S4 | 3.28 s, 0.79 s of it a still face | 2.50 s | the note slap and the turn back to camera |

- **Cut:** 39.3 s (v2 42.2), from [cut.json](cut.json) by graphe:vids `cut.py`, which measures each join's silence from the takes' audio. S1 ends at 9.5 s on the tap; S2 at 9.25 s, 0.2 s after 'rot'; S3 and S4 each start about 0.16 s before their first word.
- **Framing:** S3's face came out 4.4% smaller and 13 px right of S2's on the same set, so S3 opens punched in 1.044x and matched at the cut (face width 380 and 374 px across it, was 384 and 354). It eases back to 1x during the turn to the monitor, where the motion hides the move, and so meets S4's opening frame (faces 426 and 424 px). S1 to S2 stays a medium close-up to medium shot cut, as the script asks.
- **Overlays and captions:** [overlay-spec.json](overlay-spec.json) holds the v3 times. Word stamps come from a whisper pass over the v3 cut before the song, with each start moved out of the silence whisper stretched it into: v2 lit 'Then' 0.46 s and 'context rot' 0.37 s before they were said. S4's 'The' and 'What' are set from the audio onset, where whisper misplaced them. The 'context window' pill now fades out before 'context rot' arrives instead of overlapping it.
- **Mix:** as v2, the song 27 LU under the dialogue; the final measures -14.7 LUFS, peak -1.7 dBFS.
- **Transcript gate:** all 98 words with `--alias heff=Heph --alias hef=Heph --alias "and thropic=Anthropic"`. base.en hears S2's unchanged 'Anthropic' as 'and Thoropik' even with S2 alone, and small.en hears 'Anthropic' in the v3 final, so the audio is intact; v2 passed on whisper's window placement.

<details><summary>Rebuild v3</summary>

With the takes, `song-take2.wav` and `font/` beside the spec files, and `G` the graphe:vids `scripts/` folder:

```bash
python3 $G/cut.py cut.json cut.mkv
uv run --no-project --with pillow --with fonttools python3 $G/overlay.py overlay-spec.json bands
python3 $G/assemble.py --video cut.mkv --out final-v3.mp4 --band bands/s1@0 --band bands/s2@9.5 \
  --band bands/s3@18.75 --band bands/s4@29.166667 --music song-take2.wav --music-under 27 --lufs -13.4
```

`--lufs -13.4` lands at -14.7 after the peak limiter, matching v2.
</details>

## Audience, read on day 13

From YouTube Studio on 21 Dec 2026, about 2:35 PM, since publication.

| Views | Engaged views | Average view duration | Stayed to watch (feed) | Likes | Comments | Subscribers gained |
|---|---|---|---|---|---|---|
| 56 | 34 | 0:25 of 0:40 (63%) | 67.4% | 2 | 1, not opened | 0 |

This is the overdue 7-day reading, taken at 13 days, so do not compare it with a true 7-day number.
