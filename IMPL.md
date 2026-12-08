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

- Cut v2 adds word-by-word captions (tools/anim.py `captions`), Desktop + sent to AJ. Vids menu tour + friction log in friction-12-07.md (5501d7a).
- YouTube: UNLISTED https://youtube.com/shorts/v0u94nUWJe8 on @AJBarea (avatar menu checked; "-fg7ll" on the dashboard is a commenter), title/description from script.md, AI use Yes, not for kids, no paid promotion. Copyright checks: no issues.

## Next
1. AJ watches on phone and says go -> set Public + post pinned comment (text in script.md) as @AJBarea.
2. graphe:vids PR in techne: fold friction-12-07.md into references (one-take rule, Insert-first for music, song pull recipe, Replace danger, frame refs, VAD check, final-mix intelligibility gate, Studio "still checking" popup) and generalise tools/anim.py.
3. Merge this branch (videos/09-manager-rotation) to talks main with delivered.md.

## Verify
python3 videos/check_script.py videos/09-manager-rotation/script.md
