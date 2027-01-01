<!-- budget: 400 words -->
# Video script rules

Every script in `videos/` follows graphe:vids' writing rules, [vids-rules.md in techne](https://github.com/ajbarea/techne/blob/main/plugins/graphe/skills/vids/references/vids-rules.md): one segment per clip of 15 seconds or less, five fields per segment, double quotes only around the spoken words, every fact traced to a source, and the Shorts and long-version shapes. The rules moved there so that this repo and the skill cannot drift apart; [check_script.py](check_script.py) runs the skill's own lint.

This repo adds seven things:

1. **The working examples** are [01 Federated Agents](01-federated-agents/script.md) and [09 Manager Rotation](09-manager-rotation/script.md), with what was actually published in [09's delivered.md](09-manager-rotation/delivered.md).
2. **The disclosure is stricter than YouTube's:** every description says an AI avatar of AJ narrates, and AI use is set to Yes on upload ([README.md](README.md), Guardrails).
3. **Only published work** is covered, and nothing private appears on screen (same Guardrails).
4. **Full scenes, few retakes.** Describe the place, light, camera, clothes, props and sound of every set in enough detail to paint it, as looks in the header; [07 Streams](07-streams-alpha/script.md) is the model to copy.
5. **Every video gets its own world.** Copy the method (detailed looks, a source for every fact, the lint), never the look. A new script picks its own place, clothes, palette, music and story shape, none shared with the last few videos: 03 is a night tour of a glass control room, 11 a mock-serious sports final.
6. **A parent can follow it, and nobody is talked down to.** Use the field's real word (AI, training, model) and explain it in the same sentence; never swap in a vaguer one, like 'teaching a computer'.
7. **Show the source on screen.** When a line leans on a study, its exact headline, first author and year slide in on a drawn card. Show a picture of the real page only when its license allows it.

## The lint

```
python3 videos/check_script.py                 # every videos/*/script.md
python3 videos/check_script.py path/script.md  # one script
make videos-check                              # the same, plus every upload description
```

It needs techne's `check_script.py`: `VIDS_CHECK=<path>`, CI's pinned checkout at `.deps/techne-vids`, or a techne checkout beside this repo. `make test` runs it on every script, so CI fails a script that breaks a rule. The skill also prints a paste-ready prompt with the looks written out and clip-relative gesture times: `python3 <techne>/plugins/graphe/skills/vids/scripts/check_script.py --prompt S2 path/script.md`.
