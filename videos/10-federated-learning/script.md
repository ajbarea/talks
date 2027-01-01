<!-- budget: 5400 words -->
# Video Script: What Is Federated Learning?

Production Mode: Mode A (Google Vids, AJ's personal avatar)
Long version: Landscape 16:9 (1920x1080), 3:02 (13 clips of 14 s)
Short: Vertical 9:16 (1080x1920), 48 seconds (4 clips of 12 s)
Delivery Tone: Warm and playful, for a high-school student who has never heard the term.
Key terms: 'federated learning', 'model', 'update', 'Federated Averaging'
Known names: 'Google', 'Federated Averaging', 'Wi-Fi', 'COVID'
Order: this is the foundation video; publish it before [04, attacks on federated learning](../04-fl-attacks/script.md).
The picture: a cookie recipe that a whole town improves. The recipe is the model, each home kitchen is a phone, the mailed note is the update, and the baker is the server. It illustrates the four steps; it is not a claim about any product.
The running joke: in every overlay the 'model' token is a small cream recipe card with a cookie drawn on it. The cookie starts pale and plain, and gains chocolate chips each time the model learns, so a viewer sees it improve with the sound off. In the last second, someone takes a bite.
The source cards: when a line leans on a study, its headline slides in on a cream paper card, tilted two degrees, like a page from a magazine: the exact title in a dark serif, the first author, and the place and year. A butter yellow highlighter swipes across the key words, and the card then shrinks into a small source line. Each card is drawn, with no logo and no picture of the page, because none of the four sources has a license that clearly allows showing its page here.
Palette for every overlay: slate green panel '#21382f' at 88% opacity, milk white text '#fffaf0', butter yellow '#ffd166', raspberry '#e4476b'. Inter, sentence case. Each item fades in over 0.4 s and stays inside the middle 90% of the frame.

The looks, written out in full in every clip's prompt:

- **{bakery}:** A small-town bakery early in the morning. The presenter stands behind a worn oak counter facing the camera. On the counter: a wooden rolling pin, a dusting of white flour, a glass jar of oat cookies and a tray of round golden cookies on the right. Behind the presenter, brick shelves hold loaves of bread, and a black deck oven on the left glows orange. Soft sunrise light comes through a window on the right, and warm pendant lamps light the face. Realistic, cozy, honey-colored light, sharp focus on the face, softly blurred background, no signs and no words anywhere. Quiet room sound with a faint oven hum.
- **{kitchen}:** A small, cheerful home kitchen in the afternoon. The presenter stands at a white tiled counter facing the camera. On the counter: a blue ceramic mixing bowl with a wooden spoon in it, a small brown bottle, a sack of flour with a plain front, and a wire rack of round cookies on the right. Behind the presenter, sage green cupboards, a white fridge and a window with a potted basil plant. Bright daylight from the window lights the face from the left. Realistic, clean colors, sharp focus on the face, softly blurred background, no signs and no words anywhere. Quiet room sound.
- **{sofa}:** A lived-in living room in the evening. The presenter sits in the middle of a deep teal corduroy sofa facing the camera, with a knitted orange blanket over one arm of it. A round wooden side table on the right holds a plate with two cookies and a lit paper lamp that warms the face. Behind the sofa, a brick wall and a tall leafy plant, softly out of focus. Realistic, relaxed, warm light with gentle shadows, no signs and no words anywhere. Quiet room sound.
- **{paper-room}:** A huge warehouse with high steel shelves, filled to the ceiling with leaning towers of plain white paper and open brown cardboard boxes. The presenter stands in a narrow gap between the towers facing the camera, with loose sheets on the concrete floor. Cold white ceiling lights, a pale blue tint, faint dust in the air. Realistic, a little absurd, sharp focus on the face, the towers fading into soft blur behind, all paper blank. Low echo and a faint ventilation hum.
- **{bedroom}:** A dark bedroom at two in the morning. The presenter sits up in bed facing the camera, with a thick navy quilt over the legs. On the wooden nightstand on the right, a phone lies face down on a round charging pad with one small green light. Soft blue moonlight falls through thin curtains on the left, and a tiny amber night light warms the face. Realistic, quiet, cozy, sharp focus on the face, softly blurred background, no words anywhere. Near silence with faint crickets.
- **{mail-room}:** An old-fashioned mail room with a wall of small wooden pigeonholes full of plain envelopes behind the presenter. The presenter stands at a long pine sorting table facing the camera. On the table, on the left, a huge heap of blank white envelopes spills toward the edge; on the right, one single red envelope lies alone. Warm brass lamps hang above and light the face. Realistic, tidy woodwork, golden light, sharp focus on the face, softly blurred background, no words on anything. Quiet room sound with a faint paper rustle.
- **{hospital}:** A bright, modern hospital lobby in the daytime. The presenter stands facing the camera in front of a wide glass wall. Behind the presenter, pale wood walls, a curved white reception desk, two green plants and a few people in blue scrubs walking far away, softly out of focus. Clean daylight lights the face. Realistic, calm and hopeful, sharp focus on the face, no signs and no words anywhere. Soft lobby murmur.
- **{medium}:** Locked-off camera at eye level, medium shot from the waist up, both hands in frame, presenter centered, landscape 16:9.
- **{close}:** Locked-off camera at eye level, medium close-up from the chest up, presenter slightly left of center with open space on the right, landscape 16:9.
- **{tall}:** Locked-off camera at eye level, medium shot from the waist up, both hands in frame, presenter centered, with clear space above the head, vertical 9:16.
- **{sweater}:** The presenter keeps the avatar's own face, hair and build, and wears a soft forest green knitted crew-neck sweater and dark jeans, plain, with no logos and no jewelry. Natural blinking, relaxed shoulders, eyes on the camera lens unless told otherwise.
- **{clerk}:** The presenter keeps the avatar's own face, hair and build, and wears a 1970s office clerk's outfit: a cream short-sleeved cotton shirt, a wide mustard yellow tie pulled loose at the collar, and brown suspenders over brown wool trousers, with no logos and no jewelry. Natural blinking, tired but amused, eyes on the camera lens unless told otherwise.
- **{postal}:** The presenter keeps the avatar's own face, hair and build, and wears an old-time mail sorter's outfit: a navy wool waistcoat with plain brass buttons over a pale blue cotton shirt with the sleeves rolled to the elbow, and dark trousers, with no logos, no badge and no jewelry. Natural blinking, relaxed shoulders, eyes on the camera lens unless told otherwise.
- **{apron}:** The presenter keeps the avatar's own face, hair and build, and wears a plain white cotton t-shirt with short sleeves under a raspberry red canvas apron with a smudge of flour on the front, with no logos and no jewelry. Natural blinking, relaxed shoulders, eyes on the camera lens unless told otherwise.
- **{pajamas}:** The presenter keeps the avatar's own face, hair and build, and wears long-sleeved navy flannel pajamas with thin white piping, buttoned up, with no logos and no jewelry. Slightly sleepy eyes, natural blinking, eyes on the camera lens unless told otherwise.

Sources (cited here, never voiced; each opened and checked line by line on 21 Dec 2026):

- H. Brendan McMahan, Eider Moore, Daniel Ramage, Seth Hampson and Blaise Agüera y Arcas, [Communication-Efficient Learning of Deep Networks from Decentralized Data](https://arxiv.org/abs/1602.05629), AISTATS 2017. Segments 3, 4, 7 and 9, S2 and S3: 'leaves the training data distributed on the mobile devices, and learns a shared model by aggregating locally-computed updates'; the server 'takes a weighted average of the resulting models'; FederatedAveraging adds computation on each client before the averaging step, 'a reduction in required communication rounds by 10–100×' against synchronized stochastic gradient descent, voiced as 'checking in after every tweak'.
- Brendan McMahan and Daniel Ramage, [Federated Learning: Collaborative Machine Learning without Centralized Training Data](https://research.google/blog/federated-learning-collaborative-machine-learning-without-centralized-training-data/), Google Research, 6 Apr 2017. Segments 1 to 8, S1 to S3: standard approaches centralize the data 'on one machine or in a datacenter'; the device 'downloads the current model, improves it by learning from data on your phone, and then summarizes the changes as a small focused update'; 'Only this update to the model is sent to the cloud'; 'All the training data remains on your device'; training happens 'only when the device is idle, plugged in, and on a free wireless connection'.
- Andrew Hard and others, [Federated Learning for Mobile Keyboard Prediction](https://arxiv.org/abs/1811.03604), Google, 2018. Segments 1, 8 and 10, S4: Gboard's next-word model; '600 million sentences are processed by 1.5 million clients', all in North America; for real Gboard users the federated model improved top-1 and top-3 prediction impression recall by 1% relative to the server-trained one, voiced as 'slightly better'.
- Ittai Dayan and others, [Federated learning for predicting clinical outcomes in patients with COVID-19](https://doi.org/10.1038/s41591-021-01506-3), Nature Medicine 27, 2021. Segments 11 and 12: 'data from 20 institutes across the globe', trained in 2020 (the paper came out in 2021); the model 'predicts the future oxygen requirements of symptomatic patients'; the data 'were not shared with any of the other participating institutions or with the federated server'; average AUC over the sites' test sets rose from 0.667 for models trained at one site to 0.920, the paper's 38%, voiced as 'scored thirty-eight percent higher, on average'.

## Long version (16:9, 1920x1080)

### Segment 1 (0:00 – 0:14): The Hook

* **Environment & Lighting:** {sofa} {medium}
* **Avatar (Wardrobe & Physicality):** {sweater} Seated, holding a black phone in the right hand with its screen facing away from the camera, left hand resting on the knee. At 0:04, lowers the phone and presses it flat against the chest, as if keeping a secret. At 0:10, leans in a little and smiles.
* **Visual Overlay:** At 0:01, a phone outline on the right shows one chat bubble with 'see you' inside it, and the word 'tomorrow' slides in after it. At 0:05, a small butter yellow padlock closes over the bubble. At 0:07, the phone outline fades and a source card slides in on the right: 'Federated Learning: Collaborative Machine Learning without Centralized Training Data', 'McMahan and Ramage, Google Research, 2017', with 'without Centralized Training Data' highlighted. At 0:11, the card shrinks into a source line, and the title 'Federated learning' appears in milk white, 56 px, upper right.
* **Spoken Script:**
  "What if your phone's keyboard could learn from what you type, and your messages never left your phone? Google tried exactly that. The idea is called federated learning."
* **Vocal Direction:** Curious and warm, like the start of a good secret. A short pause after 'never left your phone'. Land 'federated learning' slowly and clearly.

---

### Segment 2 (0:14 – 0:28): The Usual Way

* **Environment & Lighting:** {paper-room} {medium}
* **Avatar (Wardrobe & Physicality):** {clerk} Standing with both arms wrapped around a tall stack of blank paper, chin just above the top sheet. At 0:19, tips the head to look up at the towers on the left. At 0:24, looks back into the lens, eyebrows raised.
* **Visual Overlay:** At 0:16, five small phone icons on the left each send one paper icon into a box on the right labeled 'one data center'. At 0:22, a 'model' token labeled 'model' drops onto the box with a small bounce, its cookie pale and plain.
* **Spoken Script:**
  "Training an AI usually starts with a giant pile of data. Everyone's examples get copied into one data center, and the AI, called a model, learns from the whole pile."
* **Vocal Direction:** Dry and amused, as if the paper is heavy. Stress 'giant pile'. Say 'the AI, called a model' slowly, since it is the word to remember.

---

### Segment 3 (0:28 – 0:42): The Flip

* **Environment & Lighting:** {bakery} {medium}
* **Avatar (Wardrobe & Physicality):** {apron} Standing behind the counter with both palms resting on the wood, one blank cream recipe card lying on the counter between them. At 0:30, turns both palms up and swaps their places in the air, one over the other. At 0:35, picks up the recipe card and holds it up beside the face.
* **Visual Overlay:** At 0:29, the paper icons stay inside the five phones and a padlock closes on each. At 0:33, the 'model' token travels out to a phone instead. At 0:36, a small label beside the recipe card: 'model = the recipe'.
* **Spoken Script:**
  "Federated learning flips that around. Your data stays on your phone, and the model comes to visit. Picture one cookie recipe that a whole town improves together."
* **Vocal Direction:** Bright, a new idea arriving. A small lift on 'comes to visit'. Friendly and inviting on 'a whole town'.

---

### Segment 4 (0:42 – 0:56): Step One: Same Recipe

* **Environment & Lighting:** {bakery} {close}
* **Avatar (Wardrobe & Physicality):** {apron} Standing behind the counter, holding a small stack of blank cream-colored cards in the left hand. At 0:44, takes the top card with the right hand and holds it out toward the camera. At 0:50, sets the stack down on the counter and nods once.
* **Visual Overlay:** At 0:42, a round raspberry badge with '1', upper right. At 0:44, one 'model' token splits into five and one drops into each phone icon. At 0:50, the caption 'download the current model'.
* **Spoken Script:**
  "Step one: the town baker gives everybody the same recipe. For your phone, that means downloading the current model, so every phone begins from the same place."
* **Vocal Direction:** Clear and steady, like a cooking show. A short beat after 'Step one'.

---

### Segment 5 (0:56 – 1:10): Step Two: Bake at Home

* **Environment & Lighting:** {kitchen} {medium}
* **Avatar (Wardrobe & Physicality):** {apron} Standing at the counter with the left hand on the blue mixing bowl, stirring slowly with the wooden spoon in the right hand. At 0:58, lets go of the spoon, takes one cookie from the rack and holds it up at shoulder height. At 1:04, tilts the head and nods, pleased, with the mouth free to speak the whole time.
* **Visual Overlay:** At 0:56, the badge '2', upper right. At 1:03, a phone outline draws itself on the right with the 'model' token inside; small chat bubbles pass behind the token, and with each one a chocolate chip pops onto its cookie, three in all. A padlock sits on the outline to the end.
* **Spoken Script:**
  "Step two: you bake at home. You taste, you tweak, you make it better. Your phone does that too: it improves the model using your data, right there on the phone."
* **Vocal Direction:** Playful and quick on 'you taste, you tweak'. Slower and exact from 'Your phone does that too'.

---

### Segment 6 (1:10 – 1:24): Step Three: Send Only the Changes

* **Environment & Lighting:** {kitchen} {close}
* **Avatar (Wardrobe & Physicality):** {apron} Standing at the counter, holding a small red envelope in the right hand at chest height. At 1:15, shakes the head once with a friendly smile. At 1:17, holds the envelope out toward the camera.
* **Visual Overlay:** At 1:10, the badge '3', upper right. At 1:13, a note card with two lines: 'more vanilla' and 'less sugar'. At 1:17, an envelope labeled 'update' leaves the phone outline while the chat bubbles stay locked inside.
* **Spoken Script:**
  "Step three: you mail back only your changes. More vanilla, less sugar. Nobody needs to see your kitchen. Your phone sends a small update, and your messages stay put."
* **Vocal Direction:** Light on 'more vanilla, less sugar'. Reassuring and firm on 'your messages stay put'.

---

### Segment 7 (1:24 – 1:38): Step Four: Average

* **Environment & Lighting:** {bakery} {medium}
* **Avatar (Wardrobe & Physicality):** {apron} Standing behind the counter with a loose pile of small red envelopes in front of both hands and one blank cream recipe card beside them. At 1:26, sweeps the envelopes together into one neat stack with both hands. At 1:29, picks up the recipe card and holds it out toward the camera, proud.
* **Visual Overlay:** At 1:24, the badge '4', upper right. At 1:26, five 'update' envelopes slide into one token labeled 'average', which flips over into a 'model' token with a golden cookie. At 1:33, a loop arrow draws around the phones and a counter ticks: 'round 1', 'round 2', 'round 3', and the cookie gains chips on every tick.
* **Spoken Script:**
  "Step four: the baker averages everyone's notes into one better recipe, and sends it out again. A server does this with updates from many phones, round after round."
* **Vocal Direction:** Satisfied, everything coming together. Even rhythm on 'round after round'.

---

### Segment 8 (1:38 – 1:52): While You Sleep, and a Question

* **Environment & Lighting:** {bedroom} {medium}
* **Avatar (Wardrobe & Physicality):** {pajamas} Sitting up in bed, one hand raised beside the cheek, mouth fully visible. At 1:41, lowers the hand and points a thumb toward the nightstand on the right. At 1:44, leans toward the camera and opens one hand, palm up, inviting an answer.
* **Visual Overlay:** At 1:39, a phone outline in a tiny striped nightcap nods off on the right. At 1:41, three small icons pop in under it one by one: 'idle', 'plugged in', 'on Wi-Fi'. At 1:44, they fade and a question card slides in: 'Which app would you pick?' with the small line 'tell me in the comments'.
* **Spoken Script:**
  "In Google's version, phones join in only when they're idle, plugged in, and on Wi-Fi. Quick question: which app on your phone would you want to learn this way?"
* **Vocal Direction:** Whispering, as if someone is asleep next door, until 'Quick question'. Then a normal, curious voice. Leave a full second of quiet after the question.

---

### Segment 9 (1:52 – 2:06): The Trick: Federated Averaging

* **Environment & Lighting:** {mail-room} {medium}
* **Avatar (Wardrobe & Physicality):** {postal} Standing at the sorting table with both forearms sunk into the heap of white envelopes on the left. At 1:56, pulls the arms free and steps toward the right side of the table. At 2:00, picks up the single red envelope and holds it up between two fingers.
* **Visual Overlay:** At 1:54, the words 'Federated Averaging' in milk white, 56 px, upper right. At 1:56, a source card slides in below them: 'Communication-Efficient Learning of Deep Networks from Decentralized Data', 'McMahan et al., AISTATS 2017', with 'Communication-Efficient' highlighted. At 2:01, the card shrinks into the source line 'McMahan et al., 2017', and a counter runs from 100 down to 1 beside a round arrow, then settles on '10 to 100 times fewer rounds'.
* **Spoken Script:**
  "One trick made it practical: Federated Averaging. Each phone learns more before it reports back. The inventors reported ten to a hundred times fewer rounds than checking in after every tweak."
* **Vocal Direction:** Say 'Federated Averaging' slowly. Build toward 'ten to a hundred times', then relax on 'than checking in after every tweak'.

---

### Segment 10 (2:06 – 2:20): Does It Work?

* **Environment & Lighting:** {sofa} {close}
* **Avatar (Wardrobe & Physicality):** {sweater} Seated, holding a black phone in both hands at chest height with its screen facing away from the camera, thumbs moving as if typing. At 2:10, looks up into the lens. At 2:16, raises one eyebrow and gives a small, pleased nod.
* **Visual Overlay:** At 2:06, a source card slides in on the right: 'Federated Learning for Mobile Keyboard Prediction', 'Hard et al., Google, 2018', with 'Mobile Keyboard Prediction' highlighted. At 2:09, it shrinks into the source line 'Hard et al., Google, 2018', and a dotted outline of North America fills with small butter yellow dots. At 2:10, a counter: '1.5 million phones'. At 2:14, two equal stacks of cookies rise, 'usual way' and 'federated', and one thin wafer lands on top of the federated stack with the label 'slightly better'.
* **Spoken Script:**
  "So, does it work? On Google's keyboard, about one and a half million phones trained a model that guessed the next word slightly better than one trained the usual way."
* **Vocal Direction:** Straight and confident. Give the number room. A small smile on 'slightly better'.

---

### Segment 11 (2:20 – 2:34): Now Swap Phones for Hospitals

* **Environment & Lighting:** {hospital} {medium}
* **Avatar (Wardrobe & Physicality):** {sweater} Standing with both hands loosely together at the waist. At 2:23, opens both arms wide at shoulder height. At 2:29, brings one hand flat to the chest and holds it there, sincere.
* **Visual Overlay:** At 2:21, the five phone icons turn into hospital icons. At 2:23, twenty small dots light up on a globe outline with the label '20 institutes, 2020'. At 2:25, the globe slides up and a source card slides in under it: 'Federated learning for predicting clinical outcomes in patients with COVID-19', 'Dayan et al., Nature Medicine, 2021', with 'patients with COVID-19' highlighted. At 2:29, the card shrinks into a source line, and a padlocked folder labeled 'patient records' appears inside each hospital icon and stays there.
* **Spoken Script:**
  "Now swap phones for hospitals. Twenty institutes around the world trained one model in 2020 to predict how much oxygen COVID patients would need, without sharing their patient data."
* **Vocal Direction:** Warmer and more serious. Clear on 'twenty institutes'. Gentle emphasis on 'without sharing'.

---

### Segment 12 (2:34 – 2:48): Better Together

* **Environment & Lighting:** {hospital} {close}
* **Avatar (Wardrobe & Physicality):** {sweater} Standing with the arms relaxed. At 2:37, raises one hand flat at chest height. At 2:38, lifts it to eye level, as if showing how tall something has grown. At 2:45, lowers it and smiles.
* **Visual Overlay:** At 2:36, two stacks of cookies rise side by side: 8 cookies for 'trained at one site' and 11 for 'trained together', which keeps the paper's 0.667 and 0.920 to scale. At 2:38, a counter runs to '+38%' above the second stack, with the small line 'average score on test data across the sites'. Small source line: 'Dayan et al., Nature Medicine 2021'.
* **Spoken Script:**
  "Tested on data from across the sites, the shared model scored thirty-eight percent higher, on average, than models trained at just one site. Learning together won."
* **Vocal Direction:** Build to 'thirty-eight percent higher', then a short pause. Quiet pride on 'Learning together won'.

---

### Segment 13 (2:48 – 3:02): Close

* **Environment & Lighting:** {sofa} {medium}
* **Avatar (Wardrobe & Physicality):** {sweater} Seated, a black phone lying face down on the left knee. At 2:51, moves one flat hand through the air from left to right, like something traveling. At 2:52, rests that hand on the phone. At 2:58, picks up a cookie from the plate on the right, raises it like a toast and grins.
* **Visual Overlay:** At 2:50, the 'model' token travels across the five phone icons. At 2:51, five padlocks close, one per phone. At 2:58, the title 'Federated learning' returns, 56 px, upper right, with a golden cookie full of chips beside it. At 3:01, a bite vanishes from that cookie, and a few crumbs fall.
* **Spoken Script:**
  "So that's federated learning. The model travels, the data stays home, and everybody gets a better recipe. Next time your keyboard guesses your word, think of cookies."
* **Vocal Direction:** Relaxed and friendly. One beat between each part of the list. A grin on 'think of cookies'.

## Short (9:16, 1080x1920)

### Segment S1 (0:00 – 0:12): The Hook

* **Environment & Lighting:** {kitchen} {tall}
* **Avatar (Wardrobe & Physicality):** {apron} Standing at the counter, holding a black phone in the left hand with its screen facing away from the camera and a golden cookie in the right hand. At 0:03, lifts the phone. At 0:07, lifts the cookie beside it and grins.
* **Visual Overlay:** At 0:01, a padlock closes over a chat bubble beside the phone. At 0:08, the pill 'Federated learning' in milk white on slate, centered at y 192.
* **Spoken Script:**
  "Your phone can help train an AI without sending anyone your messages. It works like a town sharing a cookie recipe, and it's called federated learning."
* **Vocal Direction:** Fast, bright hook. A tiny pause before 'and it's called'. Clear on 'federated learning'.

---

### Segment S2 (0:12 – 0:24): Bake at Home

* **Environment & Lighting:** {kitchen} {tall}
* **Avatar (Wardrobe & Physicality):** {apron} Standing at the counter with a black phone lying face down on the counter on the left, holding a golden cookie in the right hand at chest height. At 0:14, lifts the cookie to shoulder height. At 0:16, puts it down. At 0:19, points at the phone and nods.
* **Visual Overlay:** At 0:13, the pill '1  Same recipe for everyone', centered at y 192. At 0:15, it becomes '2  Bake at home'. At 0:17, a phone outline with a 'model' token inside appears, and three chocolate chips pop onto its cookie.
* **Spoken Script:**
  "Everyone gets the same recipe and bakes at home. That recipe is the AI model. Your phone improves it with your data, right there on the phone."
* **Vocal Direction:** Cooking-show energy. Slower and exact on 'right there on the phone'.

---

### Segment S3 (0:24 – 0:36): Send Only the Changes

* **Environment & Lighting:** {bakery} {tall}
* **Avatar (Wardrobe & Physicality):** {apron} Standing behind the counter with a loose pile of small red envelopes in front of both hands. At 0:26, holds one envelope up between two fingers. At 0:30, sweeps the pile into one neat stack. At 0:34, slides the tray of golden cookies toward the camera.
* **Visual Overlay:** At 0:24, the pill '3  Send only the changes', centered at y 192, with a note card below it: 'more vanilla', 'less sugar'. At 0:30, the pill becomes '4  Average them' and five envelopes merge into one 'model' token whose cookie is full of chips.
* **Spoken Script:**
  "Then you mail the baker only your changes. More vanilla, less sugar. The baker averages everyone's notes into one better recipe, and round two begins."
* **Vocal Direction:** Light and rhythmic. Lift on 'one better recipe'.

---

### Segment S4 (0:36 – 0:48): Your Turn

* **Environment & Lighting:** {kitchen} {tall}
* **Avatar (Wardrobe & Physicality):** {apron} Standing at the counter, both hands resting on it, with a black phone lying face down on the counter on the left. At 0:40, picks up the black phone from the counter on the left, screen facing away from the camera. At 0:43, leans in with direct eye contact and points the free hand at the camera. At 0:46, picks up a golden cookie and holds it beside the phone.
* **Visual Overlay:** At 0:36, a source card drops in, centered at y 192: 'Federated Learning for Mobile Keyboard Prediction', 'Hard et al., Google, 2018'. At 0:39, it shrinks into a source line under a counter: '1.5 million phones'. At 0:42, the question card 'Which app would you pick?'.
* **Spoken Script:**
  "Google tried it with a million and a half phones. Which app on your phone would you want to learn this way? Tell me, because..."
* **Vocal Direction:** Quick and sure on the number. Warm and curious on the question. Leave 'because' hanging, so the loop lands on 'Your phone can help train an AI'.

## Audio

Vids Music panel, one full song trimmed to each cut: 'Cheerful acoustic instrumental with plucked ukulele, soft upright bass, light brushed drums and a few glockenspiel notes, like a sunny morning in a small bakery; curious and warm, no vocals, about 100 BPM.' Mixed 24 LU under the dialogue by `assemble.py`.

## Transitions and SFX

Long: a paper flutter into Segment 2 (0:14) and out of it (0:28), 0.8 s. An oven-timer ding on each step badge (0:42, 0:56, 1:10, 1:24), 0.5 s. Crickets fade in 0.6 s before Segment 8 (1:38) and out by 1:52. An envelope slide into Segment 9 (1:52). A paper slide and a marker squeak on each source card (0:07, 1:56, 2:06, 2:25), 0.5 s. A soft rising chime as '+38%' lands (2:38). A crisp cookie crunch on the bite (3:01), 0.5 s. Every other cut is plain.

Short: an oven-timer ding on each numbered pill (0:13, 0:15, 0:24, 0:30), 0.5 s, and a whoosh on each cut, 0.5 s. The song carries 0:48 back to 0:00.

## YouTube metadata (Long)

- **Title:** What Is Federated Learning? (Explained with Cookies)
- **Description:**
  How can a phone help train an AI while your messages stay on the phone? The answer is federated learning.

  Usually, everyone's data is copied into one data center to train a model. Federated learning sends the model to the data instead. Each phone downloads the model, improves it at home and sends back a small update, and a server averages the updates into a better model. See it work on Google's keyboard and across twenty institutes around the world.

  00:00 The big idea
  00:14 The usual way
  00:28 One recipe, a whole town
  00:42 The four steps
  01:38 When your phone joins in
  01:52 Federated Averaging
  02:06 Does it work?
  02:20 From phones to hospitals
  02:48 Recap

  Sources:
  McMahan et al., AISTATS 2017: https://arxiv.org/abs/1602.05629
  Google Research, 2017: https://research.google/blog/federated-learning-collaborative-machine-learning-without-centralized-training-data/
  Hard et al., 2018: https://arxiv.org/abs/1811.03604
  Dayan et al., Nature Medicine 2021: https://doi.org/10.1038/s41591-021-01506-3

  More videos: https://youtube.com/@AJBarea

  An AI avatar of AJ narrates this video, made in Google Vids from his own verified face and voice, and the music is AI-generated.

  #FederatedLearning #MachineLearning #AI #Privacy #ComputerScience
- **Pinned comment:** Which app on your phone would you want to learn this way?
- **Tags:** federated learning, what is federated learning, federated averaging, FedAvg, machine learning for beginners, on-device learning, AI explained, privacy, Gboard, AI in hospitals, distributed learning
- **Settings:** not made for kids; AI use: Yes.

## YouTube metadata (Short)

- **Title:** Federated Learning, Explained with Cookies
- **Description:**
  Your phone can help train an AI while your messages stay on the phone. Here is federated learning as a cookie recipe.

  Sources:
  Google Research, 2017: https://research.google/blog/federated-learning-collaborative-machine-learning-without-centralized-training-data/
  Hard et al., 2018: https://arxiv.org/abs/1811.03604

  An AI avatar of AJ narrates this video, made in Google Vids from his own verified face and voice, and the music is AI-generated.

  #Shorts #FederatedLearning #MachineLearning
- **Pinned comment:** Which app on your phone would you want to learn this way?
- **Tags:** federated learning, machine learning, AI explained, on-device learning, privacy, AI for beginners
- **Settings:** not made for kids; AI use: Yes. Link the long version as the Related video once it is up.

## Assets

- AJ's avatar (Vids Me).
- Room pictures, one per set, made first and attached to every clip in that set so the room stays the same: bakery, kitchen, sofa, paper room, bedroom, mail room, hospital; portrait versions of the kitchen and the bakery for the Short.
- Props, each named in the opening pose or the set of the clip that uses it: the black phone, blank recipe cards, red envelopes, cookies.
- Overlays, drawn locally with `overlay.py`: the phone outline with chat bubbles, the phone row with padlocks, the North America outline, the 'model' token (a recipe card whose cookie runs from plain to full of chips), the phone in a nightcap, step badges 1 to 4, the update envelopes and average token, the round counter, the three condition icons, the question card, the counters, two pairs of cookie stacks, the bitten cookie, the hospital row and globe, the four source cards with their highlighter, source lines, titles and pills.
- Audio: the song above.
