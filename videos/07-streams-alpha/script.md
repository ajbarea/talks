<!-- budget: 2300 words -->
# Video Script: My AI Agents, Drawn as Rivers (Streams, alpha build, Dec 2026)

Production Mode: Mode A (Google Vids, AJ's personal avatar), with AJ's own screen recording spliced between avatar clips
Long version: Landscape 16:9 (1920x1080), about 2:36 (nine avatar clips 2:06, four screen inserts 0:30)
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

- AJ's screen recording of the klepsydra wall, 4 Dec 2026 (67 s, 1918x1050). Segments 2 to 4 and 8: the legend's own words (working rivers widen and speed up with more turns; a rising amber pool means an agent is asking AJ; roiling orange is an API error or retry; a green still is reported done), the day's counts on screen (202 commits, 31 PRs opened, 43 merged), the zoom to the last two hours, and the hover cards (who, what state, from when to when, how long).
- [klepsydra#388](https://github.com/ajbarea/klepsydra/issues/388) and [klepsydra#730](https://github.com/ajbarea/klepsydra/pull/730). Segment 7: the cast of characters; the [klepsydra README](https://github.com/ajbarea/klepsydra#readme) says the orchestrator wears Hephaestus or Athena.
- [klepsydra docs/engines.md](https://github.com/ajbarea/klepsydra/blob/main/docs/engines.md) and [fleet/brief-tail.md](https://github.com/ajbarea/klepsydra/blob/main/fleet/brief-tail.md). Segments 5 and 6: agy and Copilot run read-only or open pull requests, and everything they write is a lead Claude checks; the verify pass before a merge stays with Opus; routing follows each engine's measured record; every brief requires web research before each decision, a friction log that becomes fixes, and skills improved as they are used. [techne README](https://github.com/ajbarea/techne#readme): phylax's guards enforce the rules in hooks.
- [ajbarea/klepsydra README](https://github.com/ajbarea/klepsydra#readme) and [ajbarea/techne README](https://github.com/ajbarea/techne#readme). Segments 1, 4 and 9: several Claude Code agents at once, one orchestrator, and work that lands through reviewed pull requests.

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

*Screen insert A (8 s, `insert-A-whole-day.mp4`): the whole day on the wall, the view gliding from the characters on the left to 'now' on the right. Music only.*

---

### Segment 3 (0:28 – 0:42): The Colors Mean Something

* **Environment & Lighting:** {study} {medium}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, right hand held up beside the shoulder in a loose fist. At 0:29, raises the index finger. At 0:33, adds the middle finger. At 0:36, adds the ring finger. At 0:38, lowers the hand to the desk and nods once.
* **Visual Overlay:** Three round color chips, 90 px, stack down the right side, each with its label beside it: at 0:29 amber, 'waiting on me'; at 0:33 molten orange, 'retrying its AI service'; at 0:36 green, 'done'. All three stay to the end.
* **Spoken Script:**
  "An amber pool means an agent is waiting on me. Molten orange means it's retrying its AI service. Green means done. I can read the whole day at a glance."
* **Vocal Direction:** Even pace, one short beat after each color. Relaxed and sure on the last sentence.

*Screen insert B (8 s, `insert-B-hover-amber.mp4`): the cursor glides over the rivers and rests on an amber pool, whose card reads 'Asking you'.*

---

### Segment 4 (0:42 – 0:56): One Day in Numbers

* **Environment & Lighting:** {study} {close}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, hands loosely folded on the desk. At 0:46, lifts both eyebrows. At 0:51, gives one slow nod with a proud, closed-mouth smile.
* **Visual Overlay:** Three counters sit side by side in the lower third, each on its own dark panel: at 0:45 '202 commits', at 0:47 '31 PRs opened', at 0:49 '43 merged'. Each number counts up from 0 in 0.8 s, cream, 110 px, with its label under it in gold, 40 px.
* **Spoken Script:**
  "In twenty-four hours, this fleet made 202 commits, opened 31 pull requests and merged 43. The wall counts them as they happen."
* **Vocal Direction:** Quietly proud. Slow down on the numbers and say '202' as 'two hundred and two'.

*Screen insert C (6 s, `insert-C-zoom.mp4`): the rivers of the whole day, then one click zooms to the last two hours.*

---

### Segment 5 (0:56 – 1:10): Not Everyone Gets the Keys

* **Environment & Lighting:** {study} {medium}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated upright, calm and serious. At 1:01, raises the right hand flat, palm toward the camera, and holds it still like a gate for two seconds. At 1:06, lowers it to the desk and nods once.
* **Visual Overlay:** At 0:59, a three-row card slides in from the right edge, 620 px wide: 'Claude Opus: writes and reviews', 'Outside models: open pull requests', 'Guards: enforced in code'. A small gold key sits beside the first row. It stays to the end.
* **Spoken Script:**
  "Not every agent gets the same keys. Outside models research and open pull requests. A Claude Opus reviewer checks their work before it merges. Trust is earned."
* **Vocal Direction:** Calm and firm. A short pause before 'Trust is earned'.

---

### Segment 6 (1:10 – 1:24): It Keeps Improving

* **Environment & Lighting:** {study} {medium}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, leaning in a little, right hand resting on the desk. At 1:12, taps the desk twice with two fingers of that hand. At 1:19, turns it palm up in an open gesture and smiles.
* **Visual Overlay:** At 1:14, a loop of four gold-edged pills appears clockwise on the right side, one every 0.6 s: 'build', 'measure', 'fix', 'research'. At 1:18, 'research' glows and a thin amber arrow runs from it around the loop, circling slowly to the end.
* **Spoken Script:**
  "The rules live in code, not just prompts. Whatever trips an agent gets logged and fixed, and every decision starts with research."
* **Vocal Direction:** Steady and confident. A slight lift on 'starts with research'.

---

### Segment 7 (1:24 – 1:38): The Cast

* **Environment & Lighting:** {study} {medium}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, relaxed, already smiling. At 1:31, gives a small shrug with both palms up. At 1:35, points one finger at the camera with a grin, then rests the hand on the desk.
* **Visual Overlay:** Two round portraits from the wall, 260 px with gold rings, rise on the right side: 'Hephaestus' at 1:27 and 'Athena' at 1:29, each name under its portrait in cream.
* **Spoken Script:**
  "Each agent wears a character from myth and legend. Hephaestus runs the forge, Athena runs the fleet. Yes, I named my coworkers. They earned it."
* **Vocal Direction:** Playful. Say Hephaestus as 'heh-FESS-tus'. Pause before 'They earned it' and grin on it.

---

### Segment 8 (1:38 – 1:52): Ask the River

* **Environment & Lighting:** {study} {medium}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, right hand resting on the black wireless mouse on the desk. At 1:39, rolls the mouse wheel with one finger while glancing down at it. At 1:43, looks up into the lens, lifts that hand and points the index finger forward once, as if picking one thing out.
* **Visual Overlay:** At 1:43, a small card in the upper right, styled like the wall's own hover card: 'Athena' in gold, 'Working', '05:38 to 06:14, 36 m'. It fades out at 1:51.
* **Spoken Script:**
  "I can zoom from the whole day to the last two hours, then point at any river to see what that agent was doing, and for how long."
* **Vocal Direction:** Bright and engaged, like showing off a favorite feature. Stress 'any river'.

*Screen insert D (8 s, `insert-D-point-for-detail.mp4`): the last two hours, the cursor resting on one river after another as each card opens.*

---

### Segment 9 (1:52 – 2:06): Close

* **Environment & Lighting:** {study} {medium}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, leaning back comfortably, both hands on the desk. At 1:59, opens both hands toward the camera in a welcoming gesture. At 2:03, a small friendly wave with the right hand, then holds a warm smile to the end.
* **Visual Overlay:** At 1:58, an end card across the lower third: 'github.com/ajbarea/klepsydra' in cream, 56 px, with 'open source' in gold above it. It stays to the end.
* **Spoken Script:**
  "The agents built this view themselves, one reviewed pull request at a time. It's open source. If you research AI agents, come build with me."
* **Vocal Direction:** Warm and unhurried. A real invitation on 'come build with me', then a second of quiet.

## Audio

Vids Music panel, full song trimmed to the cut: 'Calm lo-fi with soft warm synth pads and a slow flowing bassline, like water at night; gentle, hopeful, no vocals, about 80 BPM.' Fixed volume, ducking Off; dialogue a few dB above the music (measure `mean_volume` per part after export).

## Transitions and SFX

Each cut into and out of a screen insert: a soft water swell, 0.8 s, half before and half after the cut. Counters in Segment 4: one soft tick as each number lands. Every other cut is a plain cut.

## YouTube metadata

- **Title:** My AI Agents, Drawn as Rivers (Streams alpha, Dec 2026)
- **Description:**
  I run several AI coding agents at once, and they built Streams so I can watch them work: each agent is a river.

  Amber means an agent is waiting on me, orange means it is retrying its AI service, and green means done. The agents wear characters from myth and legend; my AI manager is Hephaestus or Athena. This is the December 2026 alpha build.

  00:00 The hook
  00:14 Each agent is a river
  00:36 What the colors mean
  00:58 One day in numbers
  01:18 Not everyone gets the keys
  01:32 It keeps improving
  01:46 The cast
  02:00 Ask the river
  02:22 Close

  The code is open source: https://github.com/ajbarea/klepsydra
  Research AI agents or AI safety? Come build with me: open an issue on GitHub.

  An AI avatar of AJ narrates this video, and the music is AI-generated (Google Vids).

  #AIagents #AIsafety #ClaudeCode
- **Pinned comment:** If you could watch your AI agents work, what would you want to see first?
- **Tags:** ai agents, ai safety, claude code, agent observability, developer tools, data visualization, klepsydra
- **Settings:** not made for kids; AI use: Yes.

## Assets

- AJ's avatar (Vids Me).
- The recording: `Videos\Screen Recordings\Screen Recording 2026-12-04 063430.mp4` on AJ's PC, kept out of this public repo. A floating usage meter covers its lower middle until 0:53.8, so the inserts use only the parts and crops below.

| Insert | From | Crop (w x h, x, y), then scaled to 1920x1080 |
|---|---|---|
| A, after Segment 2 | 0:03.5 to 0:11.5 | 1408x792, x glides 0 to 510, y 24 |
| B, after Segment 3 | 0:16 to 0:24 | 1408x792, x 300, y 24 |
| C, after Segment 4 | 0:30 to 0:36 | 1052x592, x 866, y 232 |
| D, after Segment 8 | 0:55 to 1:03 | 1226x690, x 680, y 150 |

- The four inserts are cut and checked: `Desktop\Streams video\insert-A` to `insert-D`.
- Overlays, drawn locally with `overlay.py`: the title (Segment 2), color chips (3), counters (4), trust card (5), loop (6), two portraits from klepsydra's own art (7), hover card (8), end card (9).
- Audio: the Vids song above.
