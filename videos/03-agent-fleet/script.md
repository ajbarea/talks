<!-- budget: 3900 words -->
# Video Script: How a Fleet of AI Agents Builds My Software

Production Mode: Mode A (Google Vids, AJ's personal avatar)
Long version: Landscape 16:9 (1920x1080), 2:30 planned, 1:56 cut
Short: Vertical 9:16 (1080x1920), 50 seconds planned, 37.5 cut
Delivery Tone: Friendly, confident behind-the-scenes tour for people who code a little and for researchers who study AI agents.
Names: 'klepsydra', 'techne'
In the prompt: write klepsydra as klepSEEdra, put the spoken line after a colon without quotation marks, and say how he speaks in the sentence before it. The plain spelling came out as 'kleps-eye-dra' (measured 2027-01-01).
Known names: 'Claude Code', 'GitHub'
On screen: only made-up names and the two public repository links; no private repository, account, email, token or key.
Palette for every overlay: near-black panel '#0f141a' at 85% opacity with a thin cyan edge '#4cc3d9', off-white text '#eef3f6', orange '#f08a24' for 'needs you', blue '#3d8bfd' for 'working', green '#43c27a' for 'done'. Inter, sentence case. Each item fades or slides in over 0.4 s and stays inside the middle 90% of the frame; in the Short, everything sits between y 140 and y 1320, and the cards from y 790 down stop by x 955.

The looks, written out in full in every clip's prompt:

- **{study}:** A tidy home developer study at night. The presenter sits at a wide pale oak desk facing the camera. On the desk: a slim white keyboard, a white wireless mouse, a dark blue ceramic mug, and a small potted succulent on the right. A warm desk lamp on the left lights the face with soft golden light, and a cool blue glow from behind rims the shoulders. On a low cabinet behind the presenter one ultrawide monitor shows slow, soft blue rectangles of light drifting gently, fully out of focus, with no words or icons. Behind it, a plain dark wall with one floating shelf of books. Realistic, clean and calm, sharp focus on the face, softly blurred background. Quiet room sound with a faint computer fan.
- **{control-room}:** A modern control room at night, dim and calm. The presenter stands within arm's reach of a gently curved floor-to-ceiling wall made of large dark glass panels, just behind the presenter's left shoulder. The panels are smooth and empty, with thin glowing lines of cyan light along their upright edges and a thin warm amber line along the top and base of the wall. The glass is matte and shows no reflection of any person. A polished dark floor catches the glow. A warm key light from the left keeps the face bright and natural, and cool cyan light rims the hair and shoulders. Realistic, spacious and uncluttered, sharp focus on the presenter, softly blurred background. Quiet low hum of equipment.
- **{desk-shot}:** Locked-off camera at eye level, medium shot from the desk top up, both hands in frame, presenter centered, landscape 16:9.
- **{desk-close}:** Locked-off camera at eye level, medium close-up from the chest up, presenter slightly left of center with open space on the right, landscape 16:9.
- **{wall-shot}:** Locked-off camera at eye level, medium-wide shot from the knees up, presenter on the left third facing the camera, with the empty glass panels filling the right two thirds, landscape 16:9.
- **{desk-tall}:** Locked-off camera at eye level, chest-up vertical framing, presenter centered with open space above the head, portrait 9:16.
- **{wall-tall}:** Locked-off camera at eye level, waist-up vertical framing, presenter centered low in the frame with empty glass panels above and behind, portrait 9:16.
- **{outfit}:** The presenter keeps the avatar's own face, hair and build, and wears a relaxed-fit heavyweight charcoal grey cotton crew-neck t-shirt with short sleeves and plain dark jeans, with no logos and no jewelry. Natural blinking, relaxed shoulders, eyes on the camera lens unless told otherwise.

Sources (cited here, never voiced), public READMEs only:

- [ajbarea/klepsydra README](https://github.com/ajbarea/klepsydra#readme). Segments 2 to 8, 12 to 14, S2, S3: the usage bar and a portrait per Claude Code session; the fleet wall with a card per session (status, repo, worktree and branch, last exchange); the status badges (orange 'needs you', blue 'working', green 'done') with sessions that need you first; the orchestrator that keeps the queue file; `fleet/launch.sh` starting an agent from its brief; the resume service resuming a limited session at its reset; CI watch's read-only triage and its line under 'Needs you'; the local-only ledger of tokens and blocked calls.
- [ajbarea/techne README](https://github.com/ajbarea/techne#readme). Segments 9 to 11, S4: `techne:elenchus`, an independent reviewer that reproduces the load-bearing claim, traces every consumer and walks a bug-class rubric; phylax's opt-in guards on `git commit` that block attribution lines.

## Long version (16:9, 1920x1080)

### Segment 1 (0:00 – 0:10): The Hook

* **Environment & Lighting:** {study} {desk-shot}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, leaning back with hands loosely folded on the desk. At 0:03, unfolds the hands and leans in. At 0:05, sweeps the right hand slowly out to the side with an open palm, as if presenting a whole room.
* **Visual Overlay:** From 0:01, one every 0.5 s, five small dark terminal windows tile in around the presenter's head and shoulders, never over the face. Each has a blinking cursor and a made-up name: 'app-a', 'docs-site', 'api', 'web', 'tests'.
* **Spoken Script:**
  "Right now, several AI coding agents are working on my projects at once. Here's how I run them like a team."
* **Vocal Direction:** Casual and confident. A little proud on 'like a team'.

---

### Segment 2 (0:10 – 0:20): One Orchestrator

* **Environment & Lighting:** {control-room} {wall-shot}
* **Avatar (Wardrobe & Physicality):** {outfit} Standing tall, weight even. At 0:12, turns slightly and touches the nearest glass panel with the left palm. At 0:16, sweeps that hand outward along the wall, then faces the camera again.
* **Visual Overlay:** At 0:12, one large card lights up on the center panel: 'orchestrator: keeps the to-do list'. At 0:15, three thin cyan lines run out from it to three smaller cards, and a small note labeled 'brief' travels down each line.
* **Spoken Script:**
  "One orchestrator agent keeps the to-do list. Each task gets a written brief, and a script starts a fresh agent with it."
* **Vocal Direction:** Clear and even. Stress 'one orchestrator' and 'written brief'.

---

### Segment 3 (0:20 – 0:30): Its Own Copy of the Code

* **Environment & Lighting:** {control-room} {wall-shot}
* **Avatar (Wardrobe & Physicality):** {outfit} Standing, hands relaxed at the sides. At 0:23, raises both empty hands to chest height, palms facing each other and close together. At 0:26, moves the hands apart to shoulder width and holds them there.
* **Visual Overlay:** At 0:21, three agent cards sit on the panels. At 0:23, each gets a folder icon with its own label: 'app-a / fix-login', 'docs-site / new-page', 'api / add-tests'. At 0:26, a caption along the bottom: 'git worktree = a separate copy of the code on its own branch'.
* **Spoken Script:**
  "Each agent works in its own repo or git worktree: a separate copy of the code on its own branch."
* **Vocal Direction:** Plain and patient. Say 'worktree' slowly, as 'WORK-tree', like a new word.

---

### Segment 4 (0:30 – 0:40): They Run in the Background

* **Environment & Lighting:** {study} {desk-close}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, forearms on the desk, head facing the camera and eyes on the lens for the whole clip, never turning toward the monitor. At 0:32, gives a small natural nod. At 0:35, opens one hand toward the camera, palm up, just above the desk.
* **Visual Overlay:** At 0:31, the terminal windows slide toward the right edge and stack into one neat column, cursors still blinking. At 0:32, a caption under them: 'Claude Code sessions, running in the background'.
* **Spoken Script:**
  "Most of the agents are Claude Code sessions running in the background, so I built one place to see them all."
* **Vocal Direction:** Conversational, one flowing sentence with no pause after 'background', then a slight lift on 'see them all'.

---

### Segment 5 (0:40 – 0:50): klepsydra

* **Environment & Lighting:** {study} {desk-close}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, smiling. At 0:43, points straight up with the right index finger and looks up for a moment. At 0:46, brings the hand down and looks back into the lens.
* **Visual Overlay:** At 0:41, the name 'klepsydra' with 'open source' under it, upper right. At 0:43, a thin bar slides in along the top edge and fills from blue toward yellow, labeled 'usage used'. At 0:46, five small round portraits with colored rings line up beside it, one per session.
* **Spoken Script:**
  "That's klepsydra, my open-source tool. A thin bar shows how much of my usage limit is used, plus one portrait per session."
* **Vocal Direction:** Proud and easy. Pronounce klepsydra 'kleps-EE-druh', stress on EE as in 'see'.

---

### Segment 6 (0:50 – 1:00): The Fleet Wall

* **Environment & Lighting:** {control-room} {wall-shot}
* **Avatar (Wardrobe & Physicality):** {outfit} Standing beside the wall. At 0:52, taps the nearest glass panel once with the left index finger. At 0:54, steps half a pace back and opens both hands toward the wall.
* **Visual Overlay:** At 0:52, a ripple spreads from the tapped panel. At 0:53, six cards flip up across the glass in a 3 by 2 grid. Each shows a round portrait, a status badge, a made-up repo and branch such as 'app-a / fix-login', and a one-line last message such as 'tests pass, opening the pull request'.
* **Spoken Script:**
  "Click a portrait and the wall opens. One card per agent: its status, where it works, and its last message."
* **Vocal Direction:** Bright and clear, like a quick tour. One beat per item in the list.

---

### Segment 7 (1:00 – 1:10): Status at a Glance

* **Environment & Lighting:** {control-room} {wall-shot}
* **Avatar (Wardrobe & Physicality):** {outfit} Standing beside the wall, left arm free. At 1:03, points with the left hand to the upper part of the glass wall. At 1:05, lowers the pointing hand to the middle of the wall. At 1:07, lowers it once more to the lower part, then smiles at the camera.
* **Visual Overlay:** At 1:01, the cards slide into three rows. At 1:03, the top row glows orange with a diamond '!' badge: 'needs you'. At 1:05, the middle row glows blue with a round '…' badge: 'working'. At 1:07, the bottom row glows green with a round '✓' badge: 'done'.
* **Spoken Script:**
  "Agents that need me come first. Orange means waiting on me, blue means working, green means done."
* **Vocal Direction:** Crisp. One beat per color, matched to the pointing.

---

### Segment 8 (1:10 – 1:20): Right Back to Work

* **Environment & Lighting:** {study} {desk-shot}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, relaxed. At 1:13, looks down and taps the bare left wrist twice with two fingers, as if checking a watch. At 1:17, looks up and turns the right palm up with an easy smile.
* **Visual Overlay:** At 1:11, one agent card sits on the right, dimmed, labeled 'usage limit: resets at 3:00 PM'. At 1:13, a small clock beside it spins forward to 3:00. At 1:16, the card lights up blue: 'resumed'.
* **Spoken Script:**
  "When an agent reaches its usage limit, a background service resumes it at the reset time. My projects keep moving."
* **Vocal Direction:** Relaxed and pleased. Land 'keep moving' with a smile.

---

### Segment 9 (1:20 – 1:30): A Second Reader

* **Environment & Lighting:** {control-room} {wall-shot}
* **Avatar (Wardrobe & Physicality):** {outfit} Standing, hands together at the waist. At 1:23, raises the left index finger. At 1:26, points that finger to the far side of the glass wall, then looks back into the lens.
* **Visual Overlay:** At 1:21, a card labeled 'pull request' sits beside agent card 'app-a'. At 1:24, it glides across the wall to a different card with a magnifying glass, labeled 'reviewer'. At 1:27, a caption: 'the reviewer did not write this code'.
* **Spoken Script:**
  "Before a change merges, it gets fresh eyes. A different agent reviews it: one that didn't write the code."
* **Vocal Direction:** Calm and sure. Slow down on 'one that didn't write the code'.

---

### Segment 10 (1:30 – 1:40): What the Reviewer Does

* **Environment & Lighting:** {control-room} {wall-shot}
* **Avatar (Wardrobe & Physicality):** {outfit} Standing, right hand held up beside the shoulder in a loose fist. At 1:33, holds up one finger. At 1:35, two fingers. At 1:37, three fingers.
* **Visual Overlay:** Three rows appear down the glass, each with a green check that draws itself: at 1:33 'runs the main claim', at 1:35 'traces what uses the code', at 1:37 'checks a list of known bug types'.
* **Spoken Script:**
  "It does more than read. It runs the main claim, traces what uses the code, and checks known bug types."
* **Vocal Direction:** Steady, one item per beat, matched to the counting.

---

### Segment 11 (1:40 – 1:50): Gates

* **Environment & Lighting:** {study} {desk-shot}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated upright. At 1:41, leans in with raised eyebrows. At 1:44, raises the right hand flat, palm toward the camera, and holds it still for two seconds. At 1:47, lowers it to the desk and nods once.
* **Visual Overlay:** At 1:41, a card labeled 'commit' slides from the right toward a simple glowing gate. At 1:42, a caption: 'a check in code'. At 1:43, the name 'techne' with 'open source' under it. At 1:45, the gate closes with one line of the card's text highlighted in red.
* **Spoken Script:**
  "Then come gates: checks written in code. My techne plugins can block a commit that carries a banned line."
* **Vocal Direction:** Energetic, like revealing the best part. Hit 'Then' hard with a rising lift, a tiny beat after 'gates', then land 'checks written in code' with punch. Lively pitch, never flat. Pronounce techne 'TEK-nee'.

---

### Segment 12 (1:50 – 2:00): Watching the Checks

* **Environment & Lighting:** {control-room} {wall-shot}
* **Avatar (Wardrobe & Physicality):** {outfit} Standing beside the wall. At 1:51, points with the left hand to the upper part of the glass wall. At 1:54, moves the pointing hand down to the middle of the wall. At 1:58, looks at the camera and gives a small nod.
* **Visual Overlay:** From the start, a row of eight small round lights glows green along the top. At 1:51, one turns red: 'check failed on GitHub'. At 1:54, a short card opens under it: 'cause found'. At 1:57, a new line drops into a list titled 'Needs you'.
* **Spoken Script:**
  "A watcher spots failed checks on GitHub. An agent reports the cause. If one stays red, my to-do file gets a line."
* **Vocal Direction:** Brisk and clear. Land 'my to-do file' with the nod.

---

### Segment 13 (2:00 – 2:10): The Ledger

* **Environment & Lighting:** {study} {desk-shot}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, calm. At 2:03, taps the desk twice with two fingers. At 2:06, rests the open right hand flat on the center of the chest.
* **Visual Overlay:** At 2:01, a slim ledger panel slides in on the right with three made-up totals that count up: 'tokens used', 'lines changed', 'blocked actions'. At 2:06, a small padlock closes beside a caption: 'stays on this machine'.
* **Spoken Script:**
  "A ledger counts each session's usage and blocked actions, on my own machine. That data never leaves it."
* **Vocal Direction:** Calm and reassuring. Stress 'never leaves it'.

---

### Segment 14 (2:10 – 2:20): My Job

* **Environment & Lighting:** {study} {desk-close}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, leaning in with forearms on the desk. At 2:12, touches the chest lightly with the fingertips of the right hand. At 2:16, opens that hand toward the camera with a warm smile.
* **Visual Overlay:** At 2:14, three small orange 'needs you' cards rise in a row along the lower third. At 2:17, each one turns green in turn: 'answered'.
* **Spoken Script:**
  "My job is the part only a person can do. I choose the work and answer the agents waiting on me."
* **Vocal Direction:** Warm and sincere. A small smile on 'only a person can do'.

---

### Segment 15 (2:20 – 2:30): Outro

* **Environment & Lighting:** {study} {desk-shot}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, direct eye contact. At 2:22, points down toward the bottom of the frame with one finger. At 2:26, opens both hands toward the camera, eyebrows raised, inviting an answer, and holds a friendly smile to the end.
* **Visual Overlay:** At 2:21, two cards slide up in the lower third: 'klepsydra: github.com/ajbarea/klepsydra' and 'techne: github.com/ajbarea/techne'. At 2:26, a badge above them: 'Comment below'.
* **Spoken Script:**
  "Both tools are open source, linked below. If you had a team of AI agents, what would you build first?"
* **Vocal Direction:** Peer to peer and curious. End on eye contact, then a second of quiet.

---

## Short (9:16, 1080x1920)

### Segment S1 (0:00 – 0:10): The Hook

* **Environment & Lighting:** {study} {desk-tall}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, already leaning toward the camera. At 0:01, raises both eyebrows. At 0:05, sweeps the right hand out to the side with an open palm, staying inside the frame.
* **Visual Overlay:** From 0:01, one every 0.4 s, five small dark terminal windows tile in above and beside the head, never over the face, each with a blinking cursor and a made-up name: 'app-a', 'docs-site', 'api', 'web', 'tests'.
* **Spoken Script:**
  "Several AI agents are coding for me right now. Here's how I run them like a team."
* **Vocal Direction:** Fast, punchy hook from the first word.

---

### Segment S2 (0:10 – 0:20): Orchestrator and Worktrees

* **Environment & Lighting:** {control-room} {wall-tall}
* **Avatar (Wardrobe & Physicality):** {outfit} Standing. At 0:12, points straight up with the right index finger. At 0:16, holds both empty hands at chest height, palms facing each other, then moves them apart to shoulder width.
* **Visual Overlay:** At 0:12, a card above the head: 'orchestrator: keeps the to-do list'. At 0:14, three 'brief' notes drop from it to three agent cards. At 0:16, each card gets its own folder and branch, such as 'app-a / fix-login'.
* **Spoken Script:**
  "One orchestrator keeps the to-do list. Each agent gets a written brief and its own repo or git worktree."
* **Vocal Direction:** Clear and quick. Say 'worktree' as 'WORK-tree'.

---

### Segment S3 (0:20 – 0:30): The Wall

* **Environment & Lighting:** {control-room} {wall-tall}
* **Avatar (Wardrobe & Physicality):** {outfit} Standing, left arm relaxed at the side, right hand held up beside the shoulder in a loose fist from the first frame, back of the fingers folded in, palm toward the camera. At 0:25, raises only the index finger and holds one finger up, with the other fingers and the thumb folded in. At 0:27, raises the middle finger beside it and holds two fingers up. At 0:28, raises the ring finger as well, holds three fingers up and smiles. The count only goes up: one, two, three, each held still until the next.
* **Visual Overlay:** At 0:21, a grid of six agent cards fills the glass above the head, with 'klepsydra, open source' over it. The cards sort into rows as each color is named: at 0:24 orange 'needs you', at 0:26 blue 'working', at 0:28 green 'done'.
* **Spoken Script:**
  "My open-source tool, klepsydra, puts every agent on one wall. Orange waits on me, blue is working, green is done."
* **Vocal Direction:** Bright. Pronounce klepsydra 'kleps-EE-druh', stress on EE as in 'see'. One beat per color.

---

### Segment S4 (0:30 – 0:40): Reviewers and Gates

* **Environment & Lighting:** {study} {desk-tall}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated upright. At 0:32, raises one index finger. At 0:35, turns the hand flat, palm toward the camera, and holds it still for two seconds.
* **Visual Overlay:** At 0:31, a 'pull request' card glides from one agent card to a different one labeled 'reviewer', which adds a green check. At 0:35, a 'commit' card meets a glowing gate, and one line on it lights up red.
* **Spoken Script:**
  "Before code merges, a different agent reviews it. And automatic checks block commits that break my rules."
* **Vocal Direction:** Firm and clear on 'different agent' and 'automatic checks'.

---

### Segment S5 (0:40 – 0:50): Your Turn

* **Environment & Lighting:** {study} {desk-tall}
* **Avatar (Wardrobe & Physicality):** {outfit} Seated, leaning in with direct eye contact. At 0:43, opens both hands toward the camera. At 0:46, a warm, open smile, still leaning toward the camera to the end.
* **Visual Overlay:** At 0:44, a badge above the head: 'Comment below'. At 0:47, the terminal windows 'app-a', 'docs-site' and 'api' start to tile back in, as at the opening, so the Short loops.
* **Spoken Script:**
  "If you had a team of AI agents, what would you build first? Tell me below."
* **Vocal Direction:** Warm and curious. End on a rising note, so the loop runs into the opening line.

---

## Audio Prompt (30 s seamless loop, both cuts)

Instrumental only, 30 seconds, seamless loop. 96 BPM, key of A minor. Clean electronic: a soft pulsing synth bass, light glitch percussion, airy pads and a short arpeggio that feels like a busy but calm control room. Clean start and end for an infinite loop, no vocals. Mix at -22 dB under the voice.

---

## Transitions & SFX Schedule

Long version: a soft digital whoosh on each cut between the desk and the control room (0.6 s, centered on the cut). A quiet UI blip as each status color is named (segment 7). A low gate 'clunk' as the gate closes (segment 11). A light chime when the outro links appear (segment 15).

Short: a quick whoosh into each cut, 0.5 s each, and the loop bed carries the end back to 0:00.

---

## YouTube metadata (Long)

- **Title:** How a Fleet of AI Agents Builds My Software
- **Description:**
  Several AI coding agents work on my projects at once. Here is how I run them like a team.

  It is a small AI software factory: multi-agent coding with Claude Code. One orchestrator keeps the to-do list and starts each agent from a written brief. Each agent works in its own repo or git worktree. klepsydra, my open-source tool, shows every agent on one wall, with the ones waiting on me first. Before a change merges, a different agent reviews it, and gates from techne, my open-source plugins, block commits that break my rules.

  00:00 One orchestrator, several agents
  00:29 The fleet wall
  01:01 Reviewers and gates
  01:32 The ledger and my job

  klepsydra: https://github.com/ajbarea/klepsydra
  techne: https://github.com/ajbarea/techne
  techne docs: https://ajbarea.github.io/techne/
  More on AI agents: https://www.youtube.com/playlist?list=PLJCcDpivmWbw
  Research AI agents or AI safety? Come build with me: open an issue on GitHub.

  An AI avatar of AJ narrates this video. It was made in Google Vids from AJ's own verified face and voice, and the music is AI-generated.

  #AIagents #AgenticAI #ClaudeCode
- **Pinned comment:**
  If you had a team of AI agents, what would you build first?

  Both tools in this video are free and open source:
  klepsydra, the wall: https://github.com/ajbarea/klepsydra
  techne, the review steps and checks they follow: https://github.com/ajbarea/techne
- **Tags:** AI agents, multi-agent coding, AI software factory, agent teams, Claude Code, agentic coding, coding agents, AI orchestration, git worktree, AI code review, klepsydra, techne, agentic AI
- **Settings:** not made for kids; AI use: Yes.

## YouTube metadata (Short)

- **Title:** My AI Agents Code While I Watch One Wall
- **Description:**
  One orchestrator, a brief per agent, a different agent to review, and gates in code. klepsydra is my open-source tool that shows them all.

  Watch the whole story: https://youtu.be/Iorcj0AErRU
  klepsydra: https://github.com/ajbarea/klepsydra
  techne, the review steps and checks they follow: https://github.com/ajbarea/techne

  An AI avatar of AJ narrates this video. It was made in Google Vids from AJ's own verified face and voice, and the music is AI-generated.

  #AIagents #AgenticAI #ClaudeCode
- **Pinned comment:** If you had a team of AI agents, what would you build first?
- **Tags:** AI agents, multi-agent coding, AI software factory, Claude Code, agentic coding, coding agents, AI orchestration, AI code review, klepsydra, techne, agentic AI
- **Playlist:** AI Agents Explained, first. Related video: the long version.
- **Settings:** not made for kids; AI use: Yes.

---

## Assets

- AJ's personal avatar, selected in the Vids character selector.
- Overlays, drawn as described with made-up names only: the tiled terminals, the orchestrator and brief cards, the worktree folders, the usage bar and portraits, the card wall with orange, blue and green badges, the resume clock, the reviewer hand-off, the three review checks, the commit gate, the failed-check light and to-do line, the ledger panel.
- Real klepsydra screenshots (its README's `assets/`) only after checking that no private repository name, email or account appears in them; otherwise the drawn overlays.
- The 30 s audio loop above, generated once and used under both cuts.
