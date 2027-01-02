# IMPL: the channel in 2027, 2027-01-01

The current slice writes down how the YouTube channel is set up ([videos/channel/2027.md](videos/channel/2027.md)); the banner, tags and Home page it describes are live. The queue, with each video's state, is in [videos/README.md](videos/README.md).

## Done
- ✅ Scripts for 03, 04, 07, 10 and 11 pass the lint. 03 and 07 describe the set, camera, outfit and timed gestures in full, once per script (`{study}`, `{outfit}`), and graphe:vids writes them into every clip's prompt.
- ✅ 07's five screen inserts are cut.
- ✅ CI's vids-lint pin is techne 7719a36 (#623).

## Next
- 🔄 Branch `ci/skips-declared` (ajbarea/techne#763): in CI a test that skips fails the run unless `tests/ci-skips.toml` names it. Verify: `CI=true uv run pytest tests/test_ci_skips.py`. The orchestrator merges.
- 📋 03: the long video is public; upload the Short with its link.
- 📋 Channel: related video on four Shorts, end screens, and the three official series (AI agents, federated learning, Webots).
- 📋 04: record, after 10 is published.
- 📋 07, 10 and 11: read each script aloud, then generate takes with `check_script.py --prompt S<n>`. 11 records after 10.
- 📋 After 07's final cut: retime the description's chapters, one per line.

## Verify
- `VIDS_CHECK=<techne clone>/plugins/graphe/skills/vids/scripts/check_script.py make videos-check`

## Open work kept elsewhere

| Work | Where |
|---|---|
| AWARE-AI midpoint slides: import and January refresh | [aware-ai-midpoint-2027/README.md](aware-ai-midpoint-2027/README.md) |
| makesense talk: slot length, speaker split | [makesense/README.md](makesense/README.md) |
| Claude apps deck: Duet on Team plans, dead source links | [#230](https://github.com/ajbarea/talks/issues/230) |
| Claude apps deck: facts to recheck before reuse | [claude-tooling/README.md](claude-tooling/README.md) |
| Step One deck: status slide | [#228](https://github.com/ajbarea/talks/issues/228) |
| QFL deck: notes from the November read | [#227](https://github.com/ajbarea/talks/issues/227) |
| Type checking | [#226](https://github.com/ajbarea/talks/issues/226) |
| Custom thumbnails | [#47](https://github.com/ajbarea/talks/issues/47) |
| Drop `scripts/editable_pptx.py` once graphe exports editable .pptx | [techne#497](https://github.com/ajbarea/techne/issues/497) |
