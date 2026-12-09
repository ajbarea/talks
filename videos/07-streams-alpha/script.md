<!-- budget: 1700 words -->
# Video Script: My AI Agents, Drawn as Rivers (Streams, alpha build, Dec 2026)

Production Mode: Mode A (Google Vids, AJ's personal avatar), with AJ's own screen recording spliced between avatar clips
Long version: Landscape 16:9 (1920x1080), about 2:36 (avatar clips 2:06, screen inserts about 0:30)
Short: none; the wall needs the full landscape frame
Delivery Tone: Proud, warm and a little self-mocking; a progress report from a builder, for people who code a little. The point is the progression: this is the December 2026 alpha, rough edges included.
Names: 'Streams', 'Hephaestus', 'Athena'
Known names: 'Claude Opus', 'Greek'
Look: one relaxed-fit charcoal crew-neck t-shirt, no logos, and one set (the night desk), the same in every segment.
On screen: the screen inserts come from AJ's recording of the live wall (`minute-of-klepsydra.mp4`, 4 Dec 2026), cropped above the Windows taskbar so no usage meter shows. Agent rows show only character names and public klepsydra and techne issue titles.

Sources (cited here, never voiced):

- AJ's screen recording of the klepsydra wall, 4 Dec 2026 (`minute-of-klepsydra.mp4`, 1918x1050, 67 s). Segments 2 to 5: the legend's own words (working rivers widen and speed up with more turns; a rising amber pool means an agent is asking AJ; roiling orange is an API error or retry; a green still is reported done; a dam is a run queued for the heavy test lock), the day's counts on screen (202 commits, 31 PRs opened, 42 merged), the zoom to the last two hours, the hover cards.
- [klepsydra#699](https://github.com/ajbarea/klepsydra/issues/699). Segment 8: the wheel zooms over the streams and scrolls the page elsewhere; the planned fix is Ctrl + scroll to zoom and a view that fits one screen.
- [klepsydra#388](https://github.com/ajbarea/klepsydra/issues/388) and [klepsydra#730](https://github.com/ajbarea/klepsydra/pull/730). Segment 7: the cast of characters, and Hephaestus's animated idle loop on his card.
- [klepsydra docs/engines.md](https://github.com/ajbarea/klepsydra/blob/main/docs/engines.md) and [fleet/brief-tail.md](https://github.com/ajbarea/klepsydra/blob/main/fleet/brief-tail.md). Segments 5 and 6: agy and Copilot run read-only or open pull requests only, and everything they write is an unverified lead Claude checks; the verify pass before a merge stays with Opus; review cost decides routing, measured per engine; a free-engine worker's push is refused once an Opus reviewer takes the PR; every brief requires web research before each decision, a friction log that becomes fixes, and skills improved as they are used. [techne README](https://github.com/ajbarea/techne#readme): phylax's guards enforce the rules in hooks.
- [ajbarea/klepsydra README](https://github.com/ajbarea/klepsydra#readme) and [ajbarea/techne README](https://github.com/ajbarea/techne#readme). Segments 1 and 9: several Claude Code agents at once, one orchestrator, every change through a pull request and an independent review.

## Long version (16:9, 1920x1080)

### Segment 1 (0:00 – 0:14): The Hook

* **Environment & Lighting:** A tidy home developer desk at night. One wide monitor behind the avatar glows a soft amber; a warm desk lamp on the left lights the face. Wooden desk, a mug, a small plant, no brand logos, nothing readable on the monitor. Shallow depth of field, eye-level camera, medium shot, 16:9.
* **Avatar (Wardrobe & Physicality):** Relaxed-fit heavyweight charcoal crew-neck t-shirt, no logos, no jewelry. Seated, leaning slightly toward the camera. At 0:08, opens one hand toward the monitor behind.
* **Visual Overlay:** None.
* **Spoken Script:**
  "Every day, five or six AI agents write code for me at the same time. So I asked them to build a way for me to watch them work."
* **Vocal Direction:** Warm and curious, a small smile on 'watch them work'.

---

### Segment 2 (0:14 – 0:28): Each Agent Is a River

* **Environment & Lighting:** A tidy home developer desk at night. One wide monitor behind the avatar glows a soft amber; a warm desk lamp on the left lights the face. Wooden desk, a mug, a small plant, no brand logos, nothing readable on the monitor. Shallow depth of field, eye-level camera, medium close-up, 16:9.
* **Avatar (Wardrobe & Physicality):** Relaxed-fit heavyweight charcoal crew-neck t-shirt, no logos, no jewelry. Seated. At 0:20, traces a slow left-to-right line in the air with one finger.
* **Visual Overlay:** None.
* **Spoken Script:**
  "This is Streams. Each agent is a river, flowing left to right into now. When it works hard, the river gets wider and faster."
* **Vocal Direction:** Clear and unhurried, a slight lift on 'wider and faster'.

*Screen insert A (about 8 s, no avatar): the whole day on the wall, rivers flowing, the day's counts in view. Music only.*

---

### Segment 3 (0:28 – 0:42): The Colors Mean Something

* **Environment & Lighting:** A tidy home developer desk at night. One wide monitor behind the avatar glows a soft amber; a warm desk lamp on the left lights the face. Wooden desk, a mug, a small plant, no brand logos, nothing readable on the monitor. Shallow depth of field, eye-level camera, medium shot, 16:9.
* **Avatar (Wardrobe & Physicality):** Relaxed-fit heavyweight charcoal crew-neck t-shirt, no logos, no jewelry. Seated, counting on the fingers of one hand, one finger per color.
* **Visual Overlay:** None.
* **Spoken Script:**
  "An amber pool means an agent is waiting on me. Molten orange means its AI service is failing. Green means done. I can read the whole day at a glance."
* **Vocal Direction:** Even pace, a short beat after each color.

*Screen insert B (about 8 s): the molten headless-runs band, then the cursor resting on a river to open its hover card.*

---

### Segment 4 (0:42 – 0:56): Yesterday in Numbers

* **Environment & Lighting:** A tidy home developer desk at night. One wide monitor behind the avatar glows a soft amber; a warm desk lamp on the left lights the face. Wooden desk, a mug, a small plant, no brand logos, nothing readable on the monitor. Shallow depth of field, eye-level camera, medium close-up, 16:9.
* **Avatar (Wardrobe & Physicality):** Relaxed-fit heavyweight charcoal crew-neck t-shirt, no logos, no jewelry. Seated. At 0:49, raises both eyebrows and nods once.
* **Visual Overlay:** Three counters fade in over the lower third: '202 commits', '31 PRs opened', '42 merged'.
* **Spoken Script:**
  "In the last twenty-four hours, this fleet made 202 commits, opened 31 pull requests and merged 42 of them. Each one passed its checks before it merged."
* **Vocal Direction:** Quietly proud; slow down on the numbers.

---

### Segment 5 (0:56 – 1:10): Not Everyone Gets the Keys

* **Environment & Lighting:** A tidy home developer desk at night. One wide monitor behind the avatar glows a soft amber; a warm desk lamp on the left lights the face. Wooden desk, a mug, a small plant, no brand logos, nothing readable on the monitor. Shallow depth of field, eye-level camera, medium shot, 16:9.
* **Avatar (Wardrobe & Physicality):** Relaxed-fit heavyweight charcoal crew-neck t-shirt, no logos, no jewelry. Seated, serious for a moment. At 1:02, holds up one hand flat, palm out, like a gate.
* **Visual Overlay:** A three-row card on the right: 'Claude Opus: writes, reviews, merges', 'Outside models: open pull requests only', 'Guards: enforced in code'.
* **Spoken Script:**
  "Not every agent gets the same keys. Outside models can only open pull requests. Only a Claude Opus reviewer merges, and trust is earned by track record."
* **Vocal Direction:** Calm and firm; stress 'only' both times.

---

### Segment 6 (1:10 – 1:24): It Keeps Improving

* **Environment & Lighting:** A tidy home developer desk at night. One wide monitor behind the avatar glows a soft amber; a warm desk lamp on the left lights the face. Wooden desk, a mug, a small plant, no brand logos, nothing readable on the monitor. Shallow depth of field, eye-level camera, medium close-up, 16:9.
* **Avatar (Wardrobe & Physicality):** Relaxed-fit heavyweight charcoal crew-neck t-shirt, no logos, no jewelry. Seated. At 1:16, taps the desk once with two fingers, then turns that hand up in an open gesture.
* **Visual Overlay:** A small loop diagram in the lower third: 'research' to 'decide' to 'build' to 'measure', arrow back to 'research'.
* **Spoken Script:**
  "The rules live in code, not just prompts. Whatever trips an agent becomes a logged fix, and every change is researched first and proven on real work."
* **Vocal Direction:** Steady and confident; a slight lift on 'proven on real work'.

---

### Segment 7 (1:24 – 1:38): The Cast

* **Environment & Lighting:** A tidy home developer desk at night. One wide monitor behind the avatar glows a soft amber; a warm desk lamp on the left lights the face. Wooden desk, a mug, a small plant, no brand logos, nothing readable on the monitor. Shallow depth of field, eye-level camera, medium shot, 16:9.
* **Avatar (Wardrobe & Physicality):** Relaxed-fit heavyweight charcoal crew-neck t-shirt, no logos, no jewelry. Seated, smiling. At 1:31, a small shrug with both hands.
* **Visual Overlay:** None.
* **Spoken Script:**
  "Each agent wears a character from Greek myth. Hephaestus runs the forge, Athena runs the fleet. Yes, I named my coworkers. They earned it."
* **Vocal Direction:** Playful; say Hephaestus as 'heh-FESS-tus'. A grin on 'They earned it.'

*Screen insert C (about 8 s): zooming from the whole day to the last two hours.*

---

### Segment 8 (1:38 – 1:52): The Alpha Confession

* **Environment & Lighting:** A tidy home developer desk at night. One wide monitor behind the avatar glows a soft amber; a warm desk lamp on the left lights the face. Wooden desk, a mug, a small plant, no brand logos, nothing readable on the monitor. Shallow depth of field, eye-level camera, medium close-up, 16:9.
* **Avatar (Wardrobe & Physicality):** Relaxed-fit heavyweight charcoal crew-neck t-shirt, no logos, no jewelry. Seated. At 1:43, mimes scrolling a mouse wheel, then throws both hands up in mock frustration.
* **Visual Overlay:** A small tag in the top corner: 'alpha, Dec 2026'.
* **Spoken Script:**
  "It's an alpha. Try to scroll the page with your cursor on a river, and it zooms instead. The fix is already queued. Future me, enjoy this."
* **Vocal Direction:** Self-mocking and warm; a little laugh before 'Future me'.

*Screen insert D (about 6 s): the cursor drifting onto the streams mid-scroll and the view zooming by surprise.*

---

### Segment 9 (1:52 – 2:06): Close

* **Environment & Lighting:** A tidy home developer desk at night. One wide monitor behind the avatar glows a soft amber; a warm desk lamp on the left lights the face. Wooden desk, a mug, a small plant, no brand logos, nothing readable on the monitor. Shallow depth of field, eye-level camera, medium shot, 16:9.
* **Avatar (Wardrobe & Physicality):** Relaxed-fit heavyweight charcoal crew-neck t-shirt, no logos, no jewelry. Seated, leaning back, relaxed. At 2:02, a small wave to the camera.
* **Visual Overlay:** End card: 'github.com/ajbarea/klepsydra'.
* **Spoken Script:**
  "The agents built this view themselves, one reviewed pull request at a time. I'll check back when it's finished. Thanks for watching."
* **Vocal Direction:** Warm, unhurried, a smile on 'Thanks for watching'.

## Audio

Vids Music panel, full song trimmed to the cut: 'Calm lo-fi with soft warm synth pads and a slow flowing bassline, like water at night; gentle, hopeful, no vocals, about 80 BPM.' Fixed volume, ducking Off; dialogue a few dB above the music (measure `mean_volume` per part after export).

## Transitions and SFX

Each avatar-to-insert cut: a soft water swell, 0.8 s, half before and half after the cut. Insert D: a short comic 'whoosh' as the view zooms by surprise.

## YouTube metadata

- **Title:** My AI Agents, Drawn as Rivers (Streams alpha, Dec 2026)
- **Description:** I run several AI coding agents at once, and they built a view called Streams to let me watch them: each agent is a river. The agents wear Greek-myth characters; my AI manager wears Hephaestus or Athena. This is the December 2026 alpha, rough edges included. An AI avatar of me narrates; the music is AI-generated. Code: https://github.com/ajbarea/klepsydra. Chapters: 00:00 The hook, 00:14 Each agent is a river, 00:28 What the colors mean, 00:42 Yesterday in numbers, 00:56 Not everyone gets the keys, 01:10 It keeps improving, 01:24 The cast, 01:38 The alpha confession, 01:52 Close.
- **Pinned comment:** Scroll fix tracked in klepsydra#699. See you at the 1.0.
- **Tags:** ai agents, claude code, developer tools, data visualization, klepsydra
- **AI use:** Yes (avatar and music).

## Assets

- AJ's avatar (Vids Me).
- Screen inserts A to D, cut from `minute-of-klepsydra.mp4` and cropped above the taskbar (ffmpeg); timestamps picked when cutting.
- Overlays: the three counters (Segment 4), the trust card (Segment 5), the improvement loop (Segment 6), the 'alpha, Dec 2026' tag (Segment 8), the end card (Segment 9).
- Audio: the Vids song above.
