<!-- As delivered by AJ in CSCI-739 on 2026-12-01, with his own edits; script.md is the prepared version. -->
# QML talk script
Each "## heading" is one slide: press → to move to it. **[CLICK]** marks the only in-slide animations (slides 4, 5 and 10); **[CLICK/DRAG/PICK]** marks the lab controls.


---
## When do quantum circuits keep federated training data private?

Hi, I'm AJ. My QML project as actually a quantum federated learning project, and it asks one question: when a quantum model is trained the federated way, does the gradient it sends keep the training data private? Here I want to show you where this attack works and where it fails in my research, and if you want you can run the attack yourself in your browser.

---
## Three parts: the attack, a live lab, then what else might stop it

First, well talk about the attack, and why two papers disagree about it. Second, a live lab, where we change one thing at a time to break it down. and Third, we'll talk about batches, hidden labels and training.

---
## In federated learning the data stays home; each client's update, here a gradient, travels

A quick setup. Several clients, say phones or hospitals, want to train one shared model without pooling their data. Each client trains the model on its own data and sends the server only its update; in my project, thats just one gradient. The server averages the updates and sends the new model back out to each client. So the data stays home; the gradient travels. Anyone want to make a quick bet? do you guys think that gradient stays private, yes or no? type it in the chat if you want

---
## The gradient a client shares can rebuild the input it was computed from

A gradient is just a list of numbers, one per trainable angle, and that feels private, but the thing is the server knows the circuit, so it can basically play a guessing game: pick an input, compute that input's gradient, and adjust the guess until the two gradients match. If they match exactly, the guess is usually the input. **[CLICK: first "leaked" label]** That's the gradient-matching attack, and on classical networks it rebuilds images. **[CLICK: second "leaked" label]**

**[CLICK: "What I did" box]** What I did: I attacked simulated 4- and 8-qubit circuits the way a curious server would, 400 attacks with exact gradients, then shot noise, batches, hidden labels and trained circuits, 20 seeds per setting. Why you should care: these are exactly the gradients our parameter-shift code computes. With exact gradients, one input per update and a known label, every untrained circuit with one encoding layer and two or more trainable layers gave its input away on every seed. So if you typed yes: no, not in this setting.

---
## Two papers from one group disagree on whether the attack works on quantum circuits

Why isn't this settled? Two papers from the same group at JPMorgan disagree. Kumar and colleagues, in 2023, argue that expressive encodings make circuits private: many encoding frequencies give the matching loss many false dips, so the search gets lost. Papadopoulos and colleagues, in 2025, reconstruct inputs numerically once the gradient gives as many equations as unknowns or more.

They use different circuits, attacks and definitions. **[CLICK]** So my question is narrow: on one family of circuits, with one attack, where does each claim hold?

---
## The attacker knows the circuit and the angles, and solves for the input

Here's the family. Each qubit gets its input as a Y rotation. Then come ℓ trainable blocks, Y and Z rotations with a chain of CNOTs. That whole unit repeats r times, which is data re-uploading, and the output is the average Z measurement.

The attacker minimizes this loss: how far my guess's gradient is from the one I received. Zero means a perfect match.

Each attack ends one of four ways. Recovered: within 0.05 radians. Close: within 0.2. Ambiguous: a different input fits just as well, so the gradient itself can't tell them apart. Stuck: the search stopped at a worse fit. We keep stuck and ambiguous apart;since they mean very different things for privacy.

---
## At a fixed parameter count, more encoding repetitions left the search stuck more often

This is the live lab. It's a toy: one qubit, one hidden input, running in this browser. The curve is the matching loss for every possible guess, and the blue line marks the hidden input. Each restart is a ball rolling downhill. On the sphere, the blue ring is the input and the red dot is the attacker's best guess. The number to watch is restarts that found the input.

**[CLICK the circuit buttons in turn: 1×8, 2×4, 4×2, 8×1]** I'll step through the circuits, adding repetitions while keeping the total number of trainable blocks fixed. More repetitions mean more frequencies, so more dips for a restart to get trapped in. That's Kumar's mechanism. One input is a noisy sample, so at the foot of the panel the toy runs hidden inputs one to twenty, not picked. The pies thin out as repetitions grow.

On the right is what the paper measured, at 8 qubits and 120 effective parameters. Recovered seeds went from 20 of 20 at one repetition down to 2 at eight. Restarts that found the input fell from 122 to 2 of 200. And every one of those failures was stuck, not ambiguous.

---
## Stuck is not private: with 50 restarts, most stuck seeds gave up their input

But stuck only means the search gave up. The toy is now at eight repetitions with one restart, and I'll add restarts. **[DRAG the Restarts slider right]** The attacker keeps the restart with the lowest loss, so it never needs to know the truth to pick the winner. In the toy's rows, one restart recovers about half of the twenty inputs, and twenty restarts recover them all.

The paper did the same at scale. I reran the 4 hardest 8-qubit circuits with 50 restarts instead of 10. On 3 of them, recovery jumped to 17 or 18 of 20 seeds. The 8×1 circuit stayed hard: only 1.1 percent of its restarts found the input, and 15 seeds held. Its cost is unknown, not infinite. So on three of the four circuits, encoding repetitions acted like a work factor for the attacker, not a wall.

---
## With 100 shots at 8 qubits, this attack almost always failed

On a real device, the client doesn't get exact gradients. Every expectation value is estimated from shots. **[PICK from the Shots menu: 1,000, then 100, then 10]** I'll lower the shots. The dip lifts off zero and shifts, and the restarts' end points spread. The toy still finds nearly every input at a hundred shots; only at ten does the noise defeat it on several. One qubit is the easy end: its gradient is far larger than its shot noise.

At 8 qubits, noise wins. At 100 shots, at most 1 seed in 20 came within 0.2 radians, on each of the three circuits tested; at 4 qubits it was 10 to 17. At 8 qubits the noise was as large as the gradient itself. One caution: that blocks this attack, and it is not a privacy guarantee. Sedrakyan, Grosshans and Kashefi show this year that quantum noise is no substitute for the calibrated noise of differentially private training.

---
## Every batch we tried with more unknowns than effective parameters was ambiguous

Next, batches. If the client averages its gradient over several examples, the attacker has to solve for all of them at once: more unknowns, but the same number of effective parameters, the angles whose gradient can be nonzero.

Up to 0.67 unknowns per effective parameter, every circuit leaked on at least 12 of 20 seeds. **[CLICK]** From 1.14 up, none did, and these weren't stuck searches: the attacker always found a different batch that fit the gradient just as well. With more unknowns than equations, many batches are expected to fit the same gradient.

---
## Hiding the label helped a little; training the circuit made no detectable net change

Two more, briefly. If the server doesn't know the labels, it can still fit each input's weight in closed form. That recovered fewer seeds: 14 only with the labels and 3 only without, a p-value of 0.013. Most of that was batches of two on one circuit, where the extra failures were stuck: a harder search, not a hidden input.

And training the circuit first? Pooled over 3 tasks, 21 seeds were recovered only before training and 17 only after, p of 0.627. No detectable net change, though the tasks leaned opposite ways.

---
## Repetitions slowed the attack; 100 shots at 8 qubits and large batches stopped it

So, to sum up. A shared gradient can rebuild the input: with exact gradients, one input and a known label, every untrained circuit with one encoding layer and two or more trainable layers gave it away. More encoding repetitions slowed the attack, and on three of the four circuits, more restarts recovered most stuck seeds. If you remember one line, make it this one: stuck is not private. What actually blocked this attack was 100 shots per expectation value at 8 qubits, and batches with more unknowns than effective parameters, and neither one is a guarantee.

Two questions stay open. Can a client still train on gradients that noisy? And does the attacker's cost grow exponentially with the number of qubits? Two circuit sizes can't tell us. That's my talk.

---
## Thank you

Thank you. I'm pasting the lab's link in the chat now, and the QR code goes to the same place. Try to find a setting where the attack fails, then add restarts and see if it holds. I'm glad to take questions.
