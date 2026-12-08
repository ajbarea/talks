# IMPL: video 09, "I Fire My AI Manager Every Few Hours (On Purpose)" (Short)

AJ 12-07: "create it freely"; use his avatar and voice; ingredients encouraged; trim freely; retake as needed.

## Done
- Script `videos/09-manager-rotation/script.md` (both lints pass).
- Vids project (personal, authuser=ajbareaa@gmail.com): docs.google.com/videos/d/1wOUYf5S0InJtl8mS4QyGwTWSU3UWo2KnDtPRri9sFeQ, 9:16, 4 scenes inserted in order S1-S4 (12 s each, untrimmed).
- Kept takes, local copies in ~/ajsoftworks/.playwright-mcp/vid09/: s1-take2.mp4 (s1-take1 failed: "because, because"), s2-take1, s3-take1 (note reads START HERE cleanly), s4-take1. All word-perfect by faster-whisper.
- Ingredients: still-s1.jpg (S2), still-s1 + start-here-note.jpg (S3), still-s3end.jpg + note (S4). Captions cap-window/cap-rot/cap-start.png (1080x1920 overlays, tools/caps.py).
- Song: DONE in the Music panel ("Calm late-night lo-fi hip ...", 2:54, Full + Instrumental, Lyria 3.5), not yet inserted. No <audio> element in the DOM: Insert it onto the timeline, or play it once and catch the media URL, to get the file.

## Next
1. Download the song. Local final cut (1080x1920, lanczos up from 720p): trims S1 0-10.2, S2 0-9.8, S3 0-11.4, S4 0.4-11.2 (about 42 s).
   Captions (clip-relative): S2 'context window' 2.3-5.0, 'context rot' 7.7-end; S3 'START HERE' 5.0-8.6.
   Song from 0:00 under dialogue, fixed level a few dB below (measure mean_volume), 2 s fade out.
2. Transcribe the final MP4 word for word; contact sheet; send to AJ (Desktop copy).
3. YouTube @ajbarea (check channel name first): Unlisted, metadata from script.md, AI use Yes, pinned comment. AJ checks on phone, then Public.
4. File friction-12-07.md as a techne graphe:vids issue (rule change: one take + check + retake).

## Verify
python3 videos/check_script.py videos/09-manager-rotation/script.md
