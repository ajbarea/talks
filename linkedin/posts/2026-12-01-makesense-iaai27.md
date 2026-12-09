# makesense at IAAI-27 (posted Tue 2026-12-01)

Published text, first comment, people and image notes, as drafted for the post.

```text
POST (Tue 12-01, about 8:00 AM ET)
==================================
An AI agent can query every data store an analyst is granted. In makesense, plain code, not a language model, decides which queries run.

Our paper on makesense is accepted as an oral at IAAI-27, in the Emerging Applications of AI track. Ben and I present it in Montréal in February.

Intelligence analysts follow one person or organization across graph, relational and document stores. Agentic coding tools can do that legwork, but the result is only usable if oversight can see which queries ran, under what policy, and where each claim came from.

So the analyst's own agent (Claude Code, Codex, OpenCode or Antigravity) is the only generative model. Every governed query passes through a deterministic server: a policy floor no setting can switch off, read-only access, stores you lack access to kept hidden, a tamper-evident audit log, and a report linter that flags uncited claims.

We measured before hardening. A red-team battery on salary disclosure, scored with no language model, found 6 of 8 measurable probes got through ungated. After the fix, 0 of 10 did, on probes our team wrote.

We ran the same 30 questions through ten setups pairing three agent harnesses with five models. The server decided correctly in every one. The one leak came after the gate: a model fetched a salary under a purpose that allowed it, then reported it under one that did not. Purpose governs access, not use.

It all runs on public baseball data under a fictional franchise, so answers score against known facts, not opinions.

Thank you to my co-authors Ben Johnson, Jacob Tarosky and Jewel Padilla, and to Stephen and Mike at the @Laboratory for Analytic Sciences, @NC State University, where this began at SCADS 2026.

If you've put an agent near sensitive data, where did you draw the line between the model and the gate?

The extended version is in the first comment.

#AgenticAI #AIGovernance #AAAI


FIRST COMMENT (post right after)
================================
Extended version, free to read: https://doi.org/10.5281/zenodo.24537544

PEOPLE
======
Collaborators (invite, up to 5): Ben Johnson, Jacob Tarosky, Jewel Padilla.
  Pick each in the composer by affiliation: Ben = NC State / LAS or Johns Hopkins; Jacob and Jewel = NC State / LAS. Invite only 1st-degree connections (a web search found none of the three profiles).
Tag two organisation pages; each @ above only links if you pick the page from LinkedIn's dropdown while typing:
  @Laboratory for Analytic Sciences -> the LAS page at NC State
  @NC State University -> "NC State University"
If a page does not come up in the dropdown, delete the @ and leave the plain name.
If Ben, Jacob or Jewel cannot be invited as collaborators (not 1st-degree), @-tag them by name in the thanks line instead.
Stephen and Mike (LAS) are thanked by first name only, no tag.

IMAGE
=====
makesense-figure1.png (1200x1200). Alt text:
Architecture diagram. The analyst's agentic harness (Claude Code, Codex, OpenCode, Antigravity) is the only generative model. Below a trust boundary, a deterministic MCP server with no language model gates every query, enforces policy and read-only access, and feeds an audit log, report linter and handoff bundle.

AFTER POSTING: stay for the first hour; pin this post in Featured.
```
