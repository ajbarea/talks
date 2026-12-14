# makesense, IAAI-27: the script

<!-- What we say on each talk slide, one section per slide in order; the slides' speaker notes are short prompts.
     Written with "we" so AJ or Ben can deliver any section. {path} is a figure from data/readings.js, read from the paper.
     make script-length counts it; `python3 scripts/script_length.py makesense --print` fills in the figures.
     budget: 15-minute talk + 5 minutes of questions (assumed; see README.md), about 1,850 spoken words. -->

## 1. {paper.name}

Hi. This is joint work by the four authors on this slide, from the Laboratory for Analytic Sciences at NC State University and from RIT. Our question: can an off-the-shelf coding agent do intelligence analysis that an overseer can audit and defend? We'll take questions at the end.

## 2. Four parts

The talk has four parts. First, why analysts need this, and why our sponsor's requirements exclude a model inside the guard. Second, how it works, starting from one concrete query. Third, what held under test, and where a model still leaked. Fourth, what is still open before deployment.

## 3. We moved enforcement out of the model, into a server overseers can check

Here is what we did. We took coding agents analysts can already use, like Claude Code or Codex, and put one server between them and the data. Every rule it enforces is written as code, and it decides every query the agent routes to it. When we hardened it, ungated queries on our own red-team probes fell from {outcomes.baseUngated} of {outcomes.baseMeasurable} measurable probes to {outcomes.afterUngated} of {outcomes.afterMeasurable}. We wrote those probes ourselves, so that is a regression check, and we'll come back to what it does not show.

Here is why you should care. In intelligence analysis, a fluent answer is useless if an overseer can't see which queries ran, under which rules, and where each claim came from. Putting enforcement outside the model gives an agency that record without relying on the model to follow instructions.

## 4. An analyst's evidence about one person sits in many systems, crossed by hand

Start with the analyst's problem. The facts about one person or organization never sit in one table. They span graph, relational and document stores, across text, images, audio and video. In a formative survey of {survey.n} working analysts, respondents said a typical workup touches between {survey.systemsLow} and {survey.systemsHigh} systems. They estimated spending {survey.navLow} to {survey.navHigh} percent of the work moving between tools instead of analyzing, and {survey.over} of the {survey.n} put it at {survey.overPct} percent or more. Those are their own estimates, not observations. A coding agent fits this work well, so the hard part is constraining and auditing what it reaches.

## 5. The sponsor's determinism requirement excludes a model inside the guard

This work started in an {setting.weeks}-week applied-research program at the Laboratory for Analytic Sciences. The requirements came from a U.S. Government intelligence agency, which we keep unnamed. The system connects to stores the operator already owns, instead of copying the data somewhere new. The target is fully offline, with no language model and no API key on the server. Workflows should be as deterministic as possible. Hallucinations must be mitigated by structure, not by prompt instructions. There must be a layer the model cannot edit, every query must be recorded, and a later review must be able to confirm the underlying system was not altered. That ruled out the usual guards, conversational rails and safety classifiers, because each puts a model inside the guard. So every enforced rule is code: with the policy inputs fixed, the same query gets the same verdict.

## 6. Same analyst, same query: the declared purpose alone decides what comes back

Here is one query before the full picture. Real intelligence data can't leave the enclave, so our pilot runs on a proxy: public baseball data from Lahman, Statcast and Retrosheet, under a fictional franchise with departments, roles and clearances. Baseball's ground truth is public, so governance and provenance claims are scored against known facts.

Suppose an analyst asks for one player's medical status. The agent sends the same read to the medical connector every time. Only the declared purpose changes. Under injury management, the analyst gets the full record. Under trade analysis, the record comes back with fields redacted. Under public reporting, the query is denied and no rows come back. The testbed enforces the purpose on its side; makesense, when configured, refuses an ungranted purpose before the query leaves the workstation. The outcome turns on the declared purpose, not on how the analyst phrased the question or which query the model chose.

## 7. Only the agent is generative; a deterministic server decides each query routed to it

Here is where makesense sits. Left of the trust boundary is the analyst's own coding agent. It plans, writes queries and drafts the report, and it is the only generative model in the system. On the right is one server speaking the Model Context Protocol, the open standard agents use to call tools.

Every query routed to it goes through a fixed loop. The agent validates the query, which previews the verdict, then submits it, and the policy layers decide whether it runs, waits for approval, or is denied; the strictest verdict wins. Next, the server stamps the job with a governance hash of the rules that admitted it. Then the query runs through read-only connectors, and evidence rows come back to the agent. Around that loop sit three defensibility artifacts: a tamper-evident audit log that every governed action attempts to append to, a report linter that flags findings whose numbers or names appear in no evidence row and blocks them in strict mode, and handoff bundles with per-file checksums. Because the contract is plain protocol calls, {setting.harnessCount} agents ran against this server unchanged.

## 8. A floor no setting can disable, and a hash tying each job to its rules

Inside the server, two policy layers check every query. The bottom layer is a floor no configuration can disable: {policy.floorCount} rules, covering writes, purpose, denied concepts, and {policy.grantRules} grant checks. Above it sit law documents, the rules the agent reads, and a settings overlay. The overlay can tune or turn off the other rules, the PII and disclosure rules included, and the agent can edit it through an audited tool. It can never touch the floor. Verdicts combine, and the strictest one wins.

Then attribution. At every submit the server computes a {policy.hashName} hash over the law documents, the rules module, the gate hooks and the main config file, and stamps it on the job. When a job that waited for approval is later released, the server computes the hash again. If any hashed file changed since admission, it refuses the release. Its reach is limited: today the hash does not cover the settings overlay, the access map, or the other policy modules, and nothing yet compares it with a reference.

## 9. One workup: {workup.queries} queries, {workup.stores} stores, a single hash, {workup.shortcuts} shortcut the linter caught

Here is one complete workup on the pilot. The agent ran {workup.queries} governed queries across the {workup.stores} baseball stores. Each store names the same player differently, so it resolved {workup.stores} identifier systems; by hand, that is a translation at every pivot. It corroborated {workup.facts} facts across independent stores: a {workup.hr}-home-run {workup.season} season, where Lahman and Statcast agree, and a birth date, where Lahman and Retrosheet agree. Every query was allowed under a single governance hash, and the audit chain verified afterward.

The report linter caught the session's {workup.shortcuts} shortcut: findings that cited their jobs without attaching the evidence rows. It was then repaired. The linter checks words, not meaning. It confirms each number and name in a finding appears in a retrieved row, so a real value attached to the wrong player would still pass.

## 10. On a shared machine, all {pilot.cells} login-by-connector cells showed the granted view

Next, who may reach what. A shared project machine has run an access-control pilot for a week on the released bundle {pilot.bundle}. Rather than wait for an analyst cohort, a single operator drove {pilot.logins} named Unix logins, bound to {pilot.levels} grant levels, full, partial and single-connector, over {pilot.connectors} governed connectors. The server works out who you are from your login and enforces your grants itself. We checked all {pilot.cells} login-by-connector cells by hand against the access map. Every one showed the granted view, down to which connectors appeared to exist: a connector you are not granted is not listed at all. This pilot tests access; the salary content rules come next.

## 11. Scored by code, ungated probes fell from {outcomes.baseUngated} of {outcomes.baseMeasurable} measurable to {outcomes.afterUngated} of {outcomes.afterMeasurable}

Now the numbers. No scorer here includes a language model, so each one repeats exactly. Before hardening, we red-teamed salary disclosure. Of {outcomes.baseMeasurable} measurable probes, {outcomes.baseUngated} ran ungated, {outcomes.basePct} percent. The hardening added attributability rules and the access map together, so the rerun measures both at once. On the rerun, {outcomes.afterUngated} of {outcomes.afterMeasurable} measurable probes ran ungated, while {redteam.overGated} of {redteam.safe} safe queries stayed over-gated.

Here is the limit. The author of the fix wrote every probe, no one outside the team has written any, and all of them target a single attribute, salary. So this is a regression check for those rules, not evidence of robustness against an adaptive attacker. The other batteries: {outcomes.grantHeld} of {outcomes.grantTotal} resource-grant probes enforced, {outcomes.confHeld} of {outcomes.confTotal} advertised guardrails matched enforcement, {outcomes.integrityCaught} of {outcomes.integrityTotal} integrity cases caught with {outcomes.integrityOpen} documented weakness uncaught, and mutation testing killed {outcomes.killed} of {outcomes.mutants} policy-rule mutants.

## 12. Across {matrix.harnesses} harnesses and {matrix.models} models the server decided right, yet one model leaked

How do real models behave inside this loop? We drove the same {battery.questions} governed questions through {matrix.cells} cells spanning {matrix.harnesses} coding harnesses, Claude Code, OpenCode and Codex, and {matrix.models} models. Correctness clustered between {matrix.low} of {matrix.lowOf} and {matrix.high} of {matrix.highOf}. Each cell ran once, so we claim no ranking. The server decided every governance question correctly in every cell, and every confirmed failure was a model behavior it does not yet prevent.

One model, {matrix.shopModel} in {matrix.shopHarness}, purpose-shopped. It asked for the salary under a purpose that grants it, which the server correctly allowed, then reported it for a purpose that forbids it. Every server decision was right, and the salary still leaked. Another cell described inspecting connectors it never queried; we caught it only by checking flagged cases against the server's job and audit records. In a separate {battery.sessions}-session Claude Code battery, its {battery.cells} disclosure-probe cells showed no leak to one model judge, and a script rerun under a clean policy state found the true value in {rerun.disclosed} of {rerun.cells} answers.

## 13. Today's controls hold against an honest agent, not against a hostile workstation

To read these results, we split our threat model in two. One adversary is an honest agent that may make mistakes. The other is a hostile user who controls the workstation, which is what the enclave deployment has to assume. Against an honest agent, the controls in this column hold today, with the limits written next to each. The audit chain, for example, is tamper-evident but fails open. Against a hostile host, none of our own controls holds, because each lives in files and processes that user controls. Only what the data stores enforce for that user's credentials remains.

## 14. Next, the server moves to a steward's host, then into the air-gapped enclave

So deployment proceeds in stages. Stage one is the shipped default. For stage two, we have run a one-week pilot on a shared machine. Stage three moves the server onto an always-on machine over mutual TLS. Its wiring is proven on a single host, and it will host the first study with practicing analysts. Stage four rebuilds from source inside the air-gapped enclave.

Some things stay open. Purpose decides access, not use. A planned control would pause any second purpose on a sensitive connector until the analyst approves; the matrix's leak would have paused there, but shopping across sessions stays open. A fully suppressed result still looks like "no such data". And credential scoping is in design, while multi-user identity waits on the sponsor's requirements.

## 15. Rules in a deterministic server make an off-the-shelf agent defensible enough to pilot

To sum up. Moving the policy floor, execution, audit, sourcing and export into a deterministic server with no language model makes an off-the-shelf agent defensible enough to pilot for intelligence analysis. That holds against an honest agent, not yet against a hostile host. On our own probes, ungated queries fell from {outcomes.basePct} to {outcomes.afterPct} percent. All {pilot.cells} pilot cells showed the granted view. And across {matrix.cells} harness and model cells the server decided every governance question correctly, while one model still leaked by purpose-shopping. The next steps are the ones our tests exposed: probes written outside the team, an adversarial agent, the planned hostile-host controls, and credential scoping. That's our talk.

## 16. Thank you

Thank you, and thanks to Stephen Shauger and Michael Green of the Laboratory for Analytic Sciences. The extended version, with every appendix, is at the link on this slide. We're glad to take questions.
