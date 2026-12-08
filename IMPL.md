# IMPL: video 09, "I Fire My AI Manager Every Few Hours (On Purpose)" (Short)

AJ 12-07: "create it freely"; use his avatar and voice; ingredients encouraged; trim freely; retake as needed.

## Done
- Script `videos/09-manager-rotation/script.md` (both lints pass).
- Vids project (personal, authuser=ajbareaa@gmail.com): docs.google.com/videos/d/1wOUYf5S0InJtl8mS4QyGwTWSU3UWo2KnDtPRri9sFeQ, 9:16, 4 scenes inserted in order S1-S4 (12 s each, untrimmed).
- Kept takes, local copies in ~/ajsoftworks/.playwright-mcp/vid09/: s1-take2.mp4 (s1-take1 failed: "because, because"), s2-take1, s3-take1 (note reads START HERE cleanly), s4-take1. All word-perfect by faster-whisper.
- Ingredients: still-s1.jpg (S2), still-s1 + start-here-note.jpg (S3), still-s3end.jpg + note (S4). Captions cap-window/cap-rot/cap-start.png (1080x1920 overlays, tools/caps.py).
- Song: DONE in the Music panel ("Calm late-night lo-fi hip ...", 2:54, Full + Instrumental, Lyria 3.5), not yet inserted. No <audio> element in the DOM: Insert it onto the timeline, or play it once and catch the media URL, to get the file.

- Song take 2 (12-07 eve): take 1 was lost (Vids keeps no un-inserted Music result); regenerated instrumental Full 2:45, inserted at once, pulled as WAV via in-page fetch of the contribution-rt URL; VAD finds no vocals.
- Animated overlays: `tools/anim.py` renders per-scene RGBA PNG bands timed to whisper word stamps (FIRED stamp, name tag, head FULL meter, context meter fill + crumble, token counter, START HERE slap, fresh Heph, word-by-word question note). Composite + mix: final 42.2 s, -14.7 LUFS, music -22 dB (at -17 dB it masked "context rot" for whisper). Final in ~/ajsoftworks/.playwright-mcp/vid09/09-manager-rotation-final.mp4 + Desktop "Video 09 Short"; sent to AJ.

## Next
1. Explore every Vids menu (AJ 12-07: find cool features); adopt any that beat the local overlays; log finds in videos/vids-reference.md.
2. YouTube @ajbarea (check channel name first): Unlisted, metadata from script.md, AI use Yes, pinned comment. AJ checks on phone, then Public.
3. File friction-12-07.md + finds as a techne graphe:vids issue/PR (one take + check + retake; Insert music at once; whisper hallucinates on music: use vad_filter; Inter lacks U+2726; overlay tool generalised).

## Verify
python3 videos/check_script.py videos/09-manager-rotation/script.md
