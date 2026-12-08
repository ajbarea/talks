# graphe:vids session frictions (12-07, Heph d57266d6)
- Playwright "fullscreen": browser_resize only sets the page viewport (window stays 1280x720, page overflows window). Needed CDP Browser.setWindowBounds maximized + browser_resize to content (1908x928). -> playwright.md step 1.
- Playwright MCP screenshots only save under ~/ajsoftworks (scratchpad refused).
- Drive MIME for Vids projects is application/vnd.google-apps.vid (not .vids); Vids home never lists trashed projects -> use Drive trashed=true search for inventory. -> vids-reference.md.
- Two copies of check_script.py (talks/videos and graphe:vids/scripts): both passed here, but they can drift apart; one should import the other.
- Vids AI panel shows no remaining-generation count; the skill's 'check generations remain' step has no UI path documented.
- Duet sync cron fired mid-Vids session: both want the same Personal browser; deferred Duet until Vids is idle. Crons that drive a browser should check it is free.
- Script gesture times are absolute video times (rule 3), but each Omni clip starts at 0: prompts need clip-relative times; the skill should say so or the lint should convert.
- RULE CHANGE (AJ 12-07): "generate two takes" -> "one take, check it (contact sheet + transcript), retake until it passes; refine the prompt between retakes". The check is the guard, not the second take. Also: trim silly intros/endings freely; ingredients (first clip's last frame, rendered props like a START HERE note) for continuity; outfit may change freely when the script wants it.
- Collapsed AI panel: the prompt box is inert until the 'Expand' button opens it; Avatar sits under 'Add avatar or ingredients' (tile at the left of a 4-tile popover: Avatar, Drive, Photos, Upload).
- browser_run_code has no require(): inline file text (JSON-encode it first).
- Viewport 1908x928 (maximized at 1920x1080) is short: the AI panel's prompt drawer collapses; screenshots need clip to the panel.
- ci-audit report on InteFL run 47950406325: full job log refused by gh api (escape sequences), steps 7-10 missing from the archive; 'clean' covered only part of the log.
- Panel takes list oldest-first (top) and the canvas <video> is also in the DOM: pick the newest take as the last panel video, not srcs[0].
- Picking the newest take by DOM position is unreliable (6 <video> nodes, duplicates of inserted clips); fingerprint (md5) against known takes, or track the src list before/after Generate.
- DANGER: with a scene selected, a take's button turns from 'Insert' to 'Replace' and silently overwrites that scene (hit 12-07; undone with Undo). Click the empty timeline / Escape to deselect before inserting, and fingerprint the canvas clip after.

## Evening session (Heph 7f998597)
- LOST WORK: a Music result that was never inserted is gone after the browser closes or reloads (Assets > Audio stays empty), like AI clips. Insert the song the moment it passes its check.
- Song file: no download button; the panel streams `contribution-rt.usercontent.google.com/download?...filename=music.wav`. Pull it with an in-page `fetch(url, {credentials:'include'})` -> base64 -> `browser_evaluate` with `filename` (run_code has no fs). The file lands relative to ~/ajsoftworks, not the cwd.
- faster-whisper invents "I will see you in the next video." over instrumental music. Check songs and silences with `vad_filter=True` (0 speech segments = clean); tx.py should use VAD.
- Mix check: music at -17 dB masked "context rot" in the whisper transcript of the final mix; -22 dB was clean. Gate: transcribe the FINAL mix and diff it against the script (key terms must survive), not only the clean takes.
- Inter has no U+2726 (sparkle) glyph: it rendered as a box. Draw icons as shapes, or check glyph coverage before rendering text.
- Local overlay pipeline (tools/anim.py): per-scene RGBA PNG bands at 24 fps timed to whisper word stamps, composited by ffmpeg. Pops, a stamp slam, a filling and crumbling meter, a counter, sticky-note slaps, a word-by-word note, karaoke captions. Worth generalising into a graphe:vids script (timeline spec in, PNG bands out).
- Captions: highlight only the latest started word (window overlap lit two words); end each phrase before the next starts.
- ffmpeg: `-loop 1` image inputs never end, so the render ran unbounded; bound them with `-t` and `overlay=shortest=1`, and set an output `-t`.
- `pkill -f premix.mkv` killed its own shell (the pattern was in its command line). Kill by PID.
- Fresh browser once showed "Could not play media" with blank scene thumbnails; a reload fixed it (no data lost).
- Vids menus live in a frame: `[role=menu]` locators in run_code time out on submenus; use the snapshot refs (f14e...).

## Vids features found (menu tour, 12-07)
- File: **Export to YouTube** (new), **Docs to video** (new), Slides to video, Download, Export to Drive, Version history.
- Insert: AI clip, avatar, voiceover, music, image, video and audio recording, Stock & web, Captions, Text, Shapes, Table, Chart, Templates, Video placeholder.
- Captions panel: "Word emphasis" presets (8 or more; the current word is coloured), All scenes or Current scene. Default position is low in the frame, where the Shorts title and channel name cover it.
- Format/Scene: object **Animation** (Ctrl+Shift+M), scene **Transition** (Ctrl+Alt+R), scene Styles, Background. Templates gallery: about 60 layouts (tutorial, explainer, research findings, and others).
- A hidden **Debug** menu sits in the menubar.
