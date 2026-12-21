<!-- budget: 2300 words -->
# Video Script: My AI Agents, Drawn as Rivers (Streams, alpha build, Dec 2026)

Production Mode: Mode A (Google Vids, AJ's personal avatar), with AJ's own screen recording spliced between avatar clips
Long version: Landscape 16:9 (1920x1080), about 2:50 (ten avatar clips 2:20, five screen inserts 0:30)
Short: none; the wall needs the full landscape frame
Delivery Tone: Proud, warm and playful; a builder showing something he loves, for people who code a little and for researchers who study AI agents.
Names: 'Streams', 'Hephaestus', 'Athena'
Known names: 'Claude Opus'
Palette for every overlay: near-black panel '#14110e' at 85% opacity with a thin gold edge '#c9a45c', cream text '#efe6d2', amber '#e0a21b', molten orange '#d9600f', green '#1f8a5b'. Inter, sentence case. Each item fades in over 0.4 s and stays inside the middle 90% of the frame.

The looks, written out in full in every clip's prompt:

- **{study}:** A tidy home study late at night. The presenter sits at a wide walnut desk facing the camera. On the desk: a slim black keyboard, a black wireless mouse near the right hand, a white ceramic mug with faint steam, and a small potted fern on the left. A warm brass desk lamp on the left lights the face with soft golden light, and a low amber glow from behind rims the shoulders. On a low cabinet behind the presenter one wide monitor shows slow glowing ribbons of amber and deep teal light drifting from left to right like rivers seen from above, softly out of focus, with no words or icons. Behind it, a dark wooden bookshelf and a window with a few blurred city lights. Calm and cozy, realistic, rich shadows, sharp focus on the face, softly blurred background. Quiet room sound with a faint computer fan.
- **{medium}:** Locked-off camera at eye level, medium shot from the desk top up, both hands in frame, presenter centered, landscape 16:9.
- **{close}:** Locked-off camera at eye level, medium close-up from the chest up, presenter slightly left of center with open space on the right, landscape 16:9.
- **{outfit}:** The presenter keeps the avatar's own face, hair and build, and wears a relaxed-fit heavyweight charcoal grey cotton crew-neck t-shirt with short sleeves, plain, with no logos and no jewelry. Natural blinking, relaxed shoulders, eyes on the camera lens unless told otherwise.

Sources (cited here, never voiced):

- AJ's screen recording of the klepsydra wall, 4 Dec 2026 (67 s, 1918x1050). Segments 2, 4, 5, 6 and 7: the legend's own words (working rivers widen and speed up with more turns; a rising amber pool means an agent is asking AJ; roiling orange is an API error or retry; a green still is reported done), the day's counts on screen (202 commits, 31 PRs opened, 43 merged), the zoom to the last two hours, and the hover cards (who, what state, from when to when, how long).
- [klepsydra#388](https://github.com/ajbarea/klepsydra/issues/388) and [klepsydra#730](https://github.com/ajbarea/klepsydra/pull/730). Segment 3: the cast of characters; the [klepsydra README](https://github.com/ajbarea/klepsydra#readme) says the orchestrator wears Hephaestus or Athena.
- [klepsydra docs/engines.md](https://github.com/ajbarea/klepsydra/blob/main/docs/engines.md) and [fleet/brief-tail.md](https://github.com/ajbarea/klepsydra/blob/main/fleet/brief-tail.md). Segments 8 and 9: agy and Copilot run read-only or open pull requests, and everything they write is a lead Claude checks; the verify pass before a merge stays with Opus; routing follows each engine's measured record; every brief requires web research before each decision, a friction log that becomes fixes, and skills improved as they are used. [techne README](https://github.com/ajbarea/techne#readme): phylax's guards enforce the rules in hooks.
- [ajbarea/klepsydra README](https://github.com/ajbarea/klepsydra#readme) and [ajbarea/techne README](https://github.com/ajbarea/techne#readme). Segments 1, 7 and 10: several Claude Code agents at once, one orchestrator, and work that lands through reviewed pull requests. Segment 6: the README's gauge sections (always on top, percent used per account, 'route' marks the account the fleet would use next, the drag handle, Compact).

## Long version (16:9, 1920x1080)

### Segment 1 (0:00 – 0:14): The Hook

* **Environment & Lighting:** {study} {medium}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated with forearms resting on the desk, leaning slightly toward the camera with an easy half smile. At 0:08, turns the head for a moment to the glowing monitor behind and opens the right hand, palm up, toward it. At 0:11, looks back into the lens and smiles.
* **Visual Overlay:** None.
* **Spoken Script:**
  "On a busy day, five or six AI agents write code for me at the same time. So I asked them to build a way for me to watch them work."
* **Vocal Direction:** Warm and curious, like telling a friend a secret. A small smile on 'watch them work', then half a second of quiet.

---

### Segment 2 (0:14 – 0:28): Each Agent Is a River

* **Environment & Lighting:** {study} {close}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated upright, right hand raised to chest height, left hand resting out of view. At 0:17, draws one slow, flat line through the air with the right index finger, from the left side of the frame to the right side. At 0:22, brings both open hands up in front of the chest and slowly widens the space between them.
* **Visual Overlay:** At 0:15, the word 'Streams' in cream, 96 px, upper right, with one thin amber line flowing left to right under it. It fades out at 0:18.
* **Spoken Script:**
  "This is Streams. Each agent is a river, flowing left to right into now. When it works hard, the river gets wider and faster."
* **Vocal Direction:** Clear and unhurried. A short pause after 'Streams'. Lift slightly on 'wider and faster'.

*Screen insert A (6 s, `insert-A-whole-day.mp4`): the whole day on the wall, the view gliding from the characters on the left to 'now' on the right. Music only.*

---

### Segment 3 (0:28 – 0:42): The Cast

* **Environment & Lighting:** {study} {medium}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, relaxed, already smiling. At 0:35, gives a small shrug with both palms up. At 0:39, points one finger at the camera with a grin, then rests the hand on the desk.
* **Visual Overlay:** Two round portraits from the wall, 260 px with gold rings, rise on the right side: 'Hephaestus' at 0:31 and 'Athena' at 0:33, each name under its portrait in cream.
* **Spoken Script:**
  "Each agent wears a character from myth and legend. Hephaestus runs the forge, Athena runs the fleet. Yes, I named my coworkers. They earned it."
* **Vocal Direction:** Playful. Say Hephaestus as 'heh-FESS-tus'. Pause before 'They earned it' and grin on it.

---

### Segment 4 (0:42 – 0:56): The Colors Mean Something

* **Environment & Lighting:** {study} {medium}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, right hand held up beside the shoulder in a loose fist. At 0:43, raises the index finger. At 0:47, adds the middle finger. At 0:50, adds the ring finger. At 0:52, lowers the hand to the desk and nods once.
* **Visual Overlay:** Three round color chips, 90 px, stack down the right side, each with its label beside it: at 0:43 amber, 'waiting on me'; at 0:47 molten orange, 'retrying its AI service'; at 0:50 green, 'done'. All three stay to the end.
* **Spoken Script:**
  "An amber pool means an agent is waiting on me. Molten orange means it's retrying its AI service. Green means done. I can read the whole day at a glance."
* **Vocal Direction:** Even pace, one short beat after each color. Relaxed and sure on the last sentence.

*Screen insert B (6 s, `insert-B-hover-amber.mp4`): the cursor moves along a river to an amber pool, whose card reads 'Asking you'.*

---

### Segment 5 (0:56 – 1:10): Ask the River

* **Environment & Lighting:** {study} {medium}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, right hand resting on the black wireless mouse on the desk. At 0:57, clicks the mouse once while glancing down at it. At 1:01, looks up into the lens, lifts that hand and points the index finger forward once, as if picking one thing out.
* **Visual Overlay:** None.
* **Spoken Script:**
  "I can zoom from the whole day to the last two hours, then point at any river to see what that agent was doing, and for how long."
* **Vocal Direction:** Bright and engaged, like showing off a favorite feature. Stress 'any river'.

*Screen inserts C (6 s, `insert-C-zoom.mp4`) and D (5 s, `insert-D-point-for-detail.mp4`), back to back: one click zooms from the whole day to the last two hours, then the cursor rests on Athena's river and its card.*

---

### Segment 6 (1:10 – 1:24): The Floating Meter

* **Environment & Lighting:** {study} {close}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated upright, right hand raised to chest height, left hand resting out of view. At 1:19, brings both hands up in front of the chest and moves the flat palms toward each other until a small gap is left. At 1:22, lowers the left hand, pinches the right thumb and index finger as if holding a small handle, and slides that hand slowly across the chest toward the right side of the frame.
* **Visual Overlay:** None.
* **Spoken Script:**
  "A small bar floats above everything. It shows how much of each AI plan I've used and which is next. I can shrink it to one line, or drag it anywhere."
* **Vocal Direction:** Light and practical, like sharing a favorite shortcut. A short pause after 'which is next'.

*Screen insert E (7 s, `insert-E-floating-meter.mp4`): the meter in full, one menu click makes it compact, then the cursor drags it around by its handle.*

---

### Segment 7 (1:24 – 1:38): One Day in Numbers

* **Environment & Lighting:** {study} {close}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, hands loosely folded on the desk. At 1:28, lifts both eyebrows. At 1:33, gives one slow nod with a proud, closed-mouth smile.
* **Visual Overlay:** Three counters sit side by side in the lower third, each on its own dark panel: at 1:27 '202 commits', at 1:29 '31 PRs opened', at 1:31 '43 merged'. Each number counts up from 0 in 0.8 s, cream, 110 px, with its label under it in gold, 40 px.
* **Spoken Script:**
  "In twenty-four hours, this fleet made 202 commits, opened 31 pull requests and merged 43. Streams counts them as they happen."
* **Vocal Direction:** Quietly proud. Slow down on the numbers and say '202' as 'two hundred and two'.

---

### Segment 8 (1:38 – 1:52): Not Everyone Gets the Keys

* **Environment & Lighting:** {study} {medium}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated upright, calm and serious. At 1:43, raises the right hand flat, palm toward the camera, and holds it still like a gate for two seconds. At 1:48, lowers it to the desk and nods once.
* **Visual Overlay:** At 1:41, a three-row card slides in from the right edge, 620 px wide: 'Claude Opus: writes and reviews', 'Outside models: open pull requests', 'Guards: enforced in code'. A small gold key sits beside the first row. It stays to the end.
* **Spoken Script:**
  "Not every agent gets the same keys. Outside models research and open pull requests. A Claude Opus reviewer checks their work before it merges. Trust is earned."
* **Vocal Direction:** Calm and firm. A short pause before 'Trust is earned'.

---

### Segment 9 (1:52 – 2:06): It Keeps Improving

* **Environment & Lighting:** {study} {medium}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, leaning in a little, right hand resting on the desk. At 1:54, taps the desk twice with two fingers of that hand. At 2:01, turns it palm up in an open gesture and smiles.
* **Visual Overlay:** At 1:56, a loop of four gold-edged pills appears clockwise on the right side, one every 0.6 s: 'build', 'measure', 'fix', 'research'. At 2:00, 'research' glows and a thin amber arrow runs from it around the loop, circling slowly to the end.
* **Spoken Script:**
  "The rules live in code, not just prompts. Whatever trips an agent gets logged and fixed, and every decision starts with research."
* **Vocal Direction:** Steady and confident. A slight lift on 'starts with research'.

---

### Segment 10 (2:06 – 2:20): Close

* **Environment & Lighting:** {study} {medium}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, leaning back comfortably, both hands on the desk. At 2:13, opens both hands toward the camera in a welcoming gesture. At 2:17, a small friendly wave with the right hand, then holds a warm smile to the end.
* **Visual Overlay:** At 2:12, an end card across the lower third: 'github.com/ajbarea/klepsydra' in cream, 56 px, with 'open source' in gold above it. It stays to the end.
* **Spoken Script:**
  "The agents built this view themselves, one reviewed pull request at a time. It's open source. If you research AI agents, come build with me."
* **Vocal Direction:** Warm and unhurried. A real invitation on 'come build with me', then a second of quiet.

## Audio

Vids Music panel, full song trimmed to the cut: 'Calm lo-fi with soft warm synth pads and a slow flowing bassline, like water at night; gentle, hopeful, no vocals, about 80 BPM.' Fixed volume, ducking Off; dialogue a few dB above the music (measure `mean_volume` per part after export).

## Transitions and SFX

Each cut into and out of a screen insert: a soft water swell, 0.8 s, half before and half after the cut. Inserts C and D join with a plain cut. Counters in Segment 7: one soft tick as each number lands. Every other cut is a plain cut.

## YouTube metadata

- **Title:** My AI Agents, Drawn as Rivers (Streams alpha, Dec 2026)
- **Description:**
  I run several AI coding agents at once, and they built Streams so I can watch them work: each agent is a river.

  Amber means an agent is waiting on me, orange means it is retrying its AI service, and green means done. The agents wear characters from myth and legend; my AI manager is Hephaestus or Athena. This is the December 2026 alpha build.

  00:00 The hook
  00:14 Each agent is a river
  00:34 The cast
  00:48 What the colors mean
  01:08 Ask the river
  01:33 The floating meter
  01:54 One day in numbers
  02:08 Not everyone gets the keys
  02:22 It keeps improving
  02:36 Close

  The code is open source: https://github.com/ajbarea/klepsydra
  Research AI agents or AI safety? Come build with me: open an issue on GitHub.

  An AI avatar of AJ narrates this video, and the music is AI-generated (Google Vids).

  #AIagents #AIsafety #ClaudeCode
- **Pinned comment:** If you could watch your AI agents work, what would you want to see first?
- **Tags:** ai agents, ai safety, claude code, agent observability, developer tools, data visualization, klepsydra
- **Settings:** not made for kids; AI use: Yes.

## Assets

- AJ's avatar (Vids Me).
- The recording: `Videos\Screen Recordings\Screen Recording 2026-12-04 063430.mp4` on AJ's PC, kept out of this public repo. The floating meter gets its own insert (E); the other crops leave it out, since there it covers the rivers.

| Insert | From | Crop (w x h, x, y), then scaled to 1920x1080 |
|---|---|---|
| A, after Segment 2 | 0:00 to 0:03.9, slowed to 6 s | 1408x792, x glides 0 to 510, y 24 |
| B, after Segment 4 | 0:18.5 to 0:20.4, then 0:22.5 to 0:24.2, slowed to 6 s | 1408x792, x 300, y 24 |
| C, after Segment 5 | 0:30 to 0:36 | 1052x592, x 866, y 232 |
| D, right after C | 0:58.9 to 1:00.7, slowed to 5 s | 1226x690, x 680, y 150 |
| E, after Segment 6 | 0:44 to 0:46.5, then 0:48 to 0:50.5, slowed to 7 s | 1032x580, x 886, y 468; one account name covered |

- The five inserts are cut and checked: `Desktop\Streams video\insert-A` to `insert-E`.
- Overlays, drawn locally with `overlay.py`: the title (Segment 2), two portraits from klepsydra's own art (3), color chips (4), counters (7), trust card (8), loop (9), end card (10).
- Audio: the Vids song above.
