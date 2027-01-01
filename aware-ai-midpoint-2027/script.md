# AWARE-AI midpoint talk: the script

<!-- What I say on each slide, one section per slide in order; the slides' speaker notes are three short prompts.
     {readings.<key>} is a figure from federated-agents/data/readings.js; build.py fills it in, checks the sections
     against the slides, and fails past 4.5 minutes at 140 words a minute. Read out/script.md, the filled copy. -->

## 1. Learning an Organization's House Style Without Giving It Away: Federated Coding Agents with Declared Boundaries

Hi, I'm AJ Barea, a first-year PhD student in Computing and Information Sciences, in the AI Software track; my AWARE-AI advisor is Dr. Reynold Bailey. My research is about coding agents that learn an organization's house style without giving it away. I'll show the problem, my idea, the evidence so far, what else I've done this year, and what comes next.

## 2. Coding assistants miss an organization's house style, and learning it together can leak it

Here's the problem. Say an AI assistant opens a database connection directly. This team's reviewers send it back: please use our helper. That's house style: naming rules, internal tools, what reviewers reject. Most of it is never written down, and much of it isn't in public training data. Organizations could pool what they have in common and all might gain, but pooled training can reveal each one's private practice. If you put an assistant on your team, you want it to follow your rules without handing them to everyone else.

## 3. Each organization labels which repositories train a shared add-on and which stay private

Here's my idea. Each organization's agent adds two small trained add-ons to one shared open model, which stays frozen. One is trained across organizations by federated learning: each trains on its own machines, and a server combines only their updates. The other stays private. The organization declares which of its repositories are shareable, and each example takes its label from the repository it came from, so anyone can audit which add-on learns what. That gives three questions: where house style lives, whether sharing pays, and whether the boundary holds. This year is about the first.

## 4. So far, on development data, add-ons learn something project-specific at OpenStack and Qt

First, is there private style to learn at all? I built a corpus of real code review from OpenStack, Wikimedia and Qt, and in December I registered the test's pass rule on OSF. The test splits an organization's projects in half. An add-on trained on half A, its own, and one trained on half B, its sibling, both try to predict the developer's real fix on unseen reviews from half A. On development data, the own add-on wins at OpenStack and Qt, though by how much is for the sealed test; at Wikimedia, any lead is smaller than the smallest effect that matters. And the test can find a rule I plant: planted fake rules were found in {readings.planted_found} of {readings.planted_runs} splits. Whether this is convention, and not just vocabulary, is still open.

## 5. Alongside the study: a lab rotation, an oral paper, and talks

Alongside the study: in my AWARE-AI lab rotation with Professor Richard Lange's BONSAI lab, I had four pull requests merged into the lab's shared code. Our hackathon teams won two awards, and I presented makesense to our AI Software track. Our makesense paper was accepted as an oral at IAAI-27, which I present in Montréal next month, and I co-authored two chapters in the SCADS 2026 technical report. With my lab, I'm a co-author on an IEEE Intelligent Systems article and a conference paper on federated learning; we gave a talk at the Rochester Security Summit, and I gave talks to my lab and in CISC-810.

## 6. Next, sealed test months answer question 1, then I test sharing and the boundary

Here's where it stands. Because the pass rule was fixed before I opened the test data, the answer counts whichever way it falls. The sealed test months can open on February 1st at the earliest. I run the test once, and the paper on question 1 goes to ASE 2027, due March 10th. Then come questions 2 and 3: does sharing pay beyond each organization's own data, and what can the server, or anyone holding the shared add-on, learn about each organization? That last one is responsible data release, which is what AWARE-AI trains us for. So: coding agents that learn house style without giving it away, starting with where house style lives. That's my talk. Thank you.
