---
owner: heph
expires: 2026-12-20
why: AJ pastes it into LinkedIn; needs-you links it
---
<!-- budget: 2000 characters for the About text -->
# LinkedIn profile paste kit

Sections run in the order you edit the profile. Each grey block is ready to paste as it stands. Every fact comes from the CV (`cv/sections/*.tex`, main at 06f8dde), the site repo, the papers repo (the makesense IAAI-27 source included) or the 12-01 post kit. Anything those sources do not settle is marked `[check]`.

**Fix first: the live profile disagrees with the CV in four places, and the CV itself is one step behind.**

| Field | Live profile | CV |
| --- | --- | --- |
| SCADS end date | Jul 2026 | Aug 2026 |
| SCADS title | Graduate Research Scholar | Summer Research Scholar |
| Phiquest | UX Designer, Apr to May 2022 | UX Developer (Intern), Mar 2022 to May 2022 |
| Lowe's SOP bullet | "Au0thored" | "Authored" |

The CV still lists the MSR 2027 Stage 1 report as "in preparation". The papers repo records it uploaded to HotCRP (#21) on 2026-11-20, so this kit says "submitted". Update the CV to match.

## 1. Headline (220 characters max)

Leads with the strongest proof: first author of an IAAI-27 oral.

```text
PhD student at RIT · First author, IAAI-27 oral (makesense) · Coding agents and federated learning · NSF AWARE-AI trainee
```

## 2. About

The first paragraph now leads with the proof: the IAAI-27 oral, the 2026 papers and the HackerRank rank. The advisor and the traineeship follow. The Claude API and Agent SDK work is named.

```text
I'm a PhD student in Computing and Information Sciences at RIT. I'm first author of makesense, accepted as an oral paper at IAAI-27. In 2026 I co-authored two InteFL papers, in IEEE Intelligent Systems and at IJCNN, and placed 11th of 1,349 in HackerRank Orchestrate.

My PhD research, advised by Dr. Leon Reznik, asks whether a coding agent can learn a company's house style from its code reviews and share what generalizes without sharing the code. The first study tests whether that style transfers across project and organization boundaries. It is a Stage 1 registered report, submitted to MSR 2027. I built sphragis, its open harness: it collects public code review from Gerrit and GitHub under each host's terms, pseudonymizes it, and trains and scores LoRA adapters on Slurm GPU clusters. I'm also an NSF AWARE-AI trainee.

At SCADS 2026, at NC State's Laboratory for Analytic Sciences, I built makesense: an MCP server that checks and logs every query an AI coding agent runs against an analyst's data stores. Before hardening, 6 of 8 measurable red-team probes we wrote ran ungated. After it, 0 of 10 did. I also built Ariadne, a sensemaking prototype on the Claude Agent SDK, and with a teammate a motion-first pipeline that segments camouflaged objects in video.

In the Laboratory of Data Quality and Intelligent Security I work on InteFL, the lab's federated learning framework: its test suite, CI, and attack and defense tooling.

I build open tools for Claude Code: techne, a plugin marketplace for repository upkeep, code review and LaTeX builds, and keryx, which gives Claude Code a voice. For HackerRank Orchestrate I built a support-ticket triage agent on the Claude API. My AWARE-AI hackathon teams won Best AI Model and Best Presentation.

Before graduate school I was a contract software engineer at Lowe's. I hold an MS in Software Engineering from RIT and a BS in Computer Engineering from USF.

Papers and code: ajbarea.github.io. Email: ajbareaa@gmail.com.
```

Character count: 1,982 of the 2,000 budget (LinkedIn allows 2,600). The first paragraph, 267 characters, is what shows before "see more".

**Top skills to tag under About (up to 5):** Federated Learning · AI Agents · Software Engineering · PyTorch · Python

## 3. Education: add the PhD (missing today)

Add education, then fill the fields:

| Field | Paste |
| --- | --- |
| School | Rochester Institute of Technology |
| Degree | Doctor of Philosophy - PhD |
| Field of study | Computing and Information Sciences |
| Start date | Aug 2026 |
| End date (or expected) | leave blank `[check]`: the CV gives no expected year |
| Grade | leave blank |
| Activities and societies | `NSF AWARE-AI National Research Traineeship (NRT), AI Software track` |
| Skills | Federated Learning, AI Agents, Empirical Software Engineering |

Description:

```text
Advisor: Dr. Leon Reznik.
First study: a pre-registered test of whether house style learned from code review transfers across project and organization boundaries. Stage 1 registered report submitted to MSR 2027.
```

**RIT MS entry:** the dates and GPA are right. Add this description, from the CV:

```text
GPA 4.0. Capstone: Enhancing Federated Learning Execution Framework.
```

**USF BS entry:** leave it as it is.

## 4. Experience

Split the RIT entry into three roles grouped under RIT (Add position, same company), so each one has its own dates. The live "Graduate Research And Teaching Assistant" entry becomes the second and third roles below.

### 4a. RIT, Doctoral Researcher (new)

| Field | Paste |
| --- | --- |
| Title | Doctoral Researcher |
| Company | Rochester Institute of Technology |
| Dates | Aug 2026 to present |

```text
My PhD research is on coding agents that learn a company's house style from its code reviews.
• Designed a pre-registered test of whether learned house style transfers at the project or the organization boundary. The Stage 1 registered report is submitted to MSR 2027.
• Built sphragis (github.com/ajbarea/sphragis), the open harness for that test. It pseudonymizes public code review from Gerrit and GitHub at ingestion, seals the test window by hash, and trains and scores LoRA adapters on Slurm GPU clusters.
```

### 4b. RIT, Graduate Research Assistant (update the bullets)

Yes, these need an update. The live bullets do not name the two InteFL papers, which are now published. Lead with them.

| Field | Paste |
| --- | --- |
| Title | Graduate Research Assistant |
| Company | Rochester Institute of Technology |
| Dates | May 2025 to present |

```text
Laboratory of Data Quality and Intelligent Security (LDQIS). Advisor: Dr. Leon Reznik.
• Co-author of two InteFL papers: IEEE Intelligent Systems 41(4), 2026, and IJCNN 2026 (IEEE WCCI, Maastricht).
• Built the pytest suite for InteFL, the lab's federated learning framework: 80%+ coverage, run in GitHub Actions CI.
• Built InteFL's attack and defense tooling: per-round schedules that start, stop and stack label-flipping and Gaussian-noise poisoning, a multi-token sequence replacement attack, before/after snapshots of each attack, and the FreqFed robust aggregation strategy.
• Added Hugging Face loaders for financial, legal and biomedical text, and let InteFL's experiment-planning agent run on Claude, any OpenAI-compatible vendor, or local Ollama and vLLM models.
• Built the lab's new website (Astro, Tailwind, git-backed CMS) to replace its Flask site.
```

### 4c. RIT, Teaching Assistant

| Field | Paste |
| --- | --- |
| Title | Teaching Assistant, Software Architecture |
| Company | Rochester Institute of Technology |
| Dates | Aug 2025 to Dec 2025 |

```text
• Taught a full class session while the instructor was away.
• Led recitations and office hours on design patterns, architectural styles, and quality attributes and tactics.
• Graded assignments with written feedback.
Guest lecture: "TraceFL: Debugging Federated Learning Systems", Software Quality Assurance, RIT, fall 2025.
```

### 4d. NC State, SCADS (rewrite: past tense, outcomes first)

| Field | Paste |
| --- | --- |
| Title | Summer Research Scholar |
| Company | Laboratory for Analytic Sciences, NC State University `[check]` which company page LinkedIn offers |
| Dates | May 2026 to Aug 2026 |
| Location | `[check]`: the CV gives none |

```text
SCADS (Summer Conference on Applied Data Science), Laboratory for Analytic Sciences.
• Built makesense, an MCP server that checks and logs every query an analyst's AI coding agent runs against graph, relational and document stores. A rule-based server approves each query.
• Cut ungated red-team probes from 6 of 8 to 0 of 10, scored with no language model in the loop.
• First author of the makesense paper, accepted as an oral at IAAI-27 (Montréal, February 2027).
• Co-authored two chapters of the SCADS 2026 Technical Report: makesense (pp. 7-34) and video-motion (pp. 253-284).
• With Ben Johnson, built video-motion: a motion-first pipeline that segments camouflaged objects in video.
• Prototyped Ariadne on the Claude Agent SDK. It traces an entity's evidence across graph, relational and text stores into a cited analytic note.
```

### 4e. Lowe's (fix the typo; tighten from the CV)

```text
Distribution Management Systems.
• Cut daily error logs by 150,000 entries across regional distribution centers through debugging, log analysis and performance work.
• Authored standard operating procedures that cut new-engineer onboarding time by 80%.
• Built a full-stack internal tool for database queries and SQL script generation.
• Performed Tier 3 root cause analysis on production issues.
```

The CV title is "Software Engineer (Contract)". Use it if the live title differs.

### 4f. Phiquest

Match the CV: title **UX Developer**, employment type Internship, **Mar 2022 to May 2022** `[check]` which dates are right; the CV and the site both say March.

```text
• Built a blockchain-based document authenticator Chrome extension in Node.js.
• Designed wireframes for web applications.
```

## 5. Publications (new section)

Add profile section, then Recommended, then Add publications. Under Authors, link co-authors who are your connections. A linked co-author must approve before the entry shows on their profile. Newest and strongest first.

**1. makesense (IAAI-27)**

| Field | Paste |
| --- | --- |
| Title | makesense: Governed Agentic Sensemaking over Heterogeneous Data Stores for Intelligence Analysis |
| Publisher | Innovative Applications of Artificial Intelligence (IAAI-27), Montréal, Canada |
| Date | leave blank until the proceedings appear `[check]` whether LinkedIn takes a 2027 date |
| Authors | AJ Barea, Benjamin K. Johnson, Jacob H. Tarosky, Jewel G. Padilla |
| URL | https://doi.org/10.5281/zenodo.24537544 |

```text
Accepted as an oral presentation, Emerging Applications of AI track. I'm first author. makesense lets an analyst's AI coding agent query graph, relational and document stores through a rule-based server that enforces policy, keeps a tamper-evident audit log and flags uncited claims. Before hardening, 6 of 8 measurable red-team probes ran ungated; after it, 0 of 10 did. The link is the extended version.
```

**2. InteFL Framework (IEEE Intelligent Systems)**

| Field | Paste |
| --- | --- |
| Title | InteFL Framework: Optimizing Federated Learning With Metacognition for Application Design and Deployment |
| Publisher | IEEE Intelligent Systems, vol. 41, no. 4, pp. 44-55 |
| Date | 2026, month `[check]` |
| Authors | Dmitrii Korobeinikov, Raman Zatsarenko, Sergei Chuprov, AJ Barea, Leon Reznik |
| URL | https://doi.org/10.1109/MIS.2026.3658072 |

```text
Journal article on InteFL, the federated learning framework of RIT's Laboratory of Data Quality and Intelligent Security. I work on its test suite, CI, and attack and defense tooling.
```

**3. InteFL (IJCNN 2026)**

| Field | Paste |
| --- | --- |
| Title | InteFL: Framework for AI-Assisted Design of Trustworthy and Efficient Federated Learning Applications |
| Publisher | International Joint Conference on Neural Networks (IJCNN 2026), IEEE WCCI, Maastricht, Netherlands |
| Date | 2026, month `[check]` |
| Authors | Dmitrii Korobeinikov, AJ Barea, Leon Reznik, Raman Zatsarenko, Sergei Chuprov, Angel Peredo |
| URL | https://doi.org/10.1109/IJCNN69854.2026.11730045 |

```text
Conference paper on InteFL's AI-assisted design of federated learning applications that are trustworthy and efficient.
```

**4. makesense chapter (SCADS 2026 Technical Report)**

| Field | Paste |
| --- | --- |
| Title | makesense: A Governed Offline Interface for Multi-Source Intelligence Sensemaking |
| Publisher | SCADS 2026 Technical Report, pp. 7-34, Laboratory for Analytic Sciences, NC State University |
| Date | Oct 2026 |
| Authors | Jewel G. Padilla, AJ Barea, Benjamin K. Johnson, Jacob H. Tarosky |
| URL | https://ncsu-las.org/2026/10/las-releases-scads-2026-technical-report/ |

**5. video-motion chapter (SCADS 2026 Technical Report)**

| Field | Paste |
| --- | --- |
| Title | video-motion: Motion-First Segmentation of Camouflaged Objects in Video at Field-Deployable Speed |
| Publisher | SCADS 2026 Technical Report, pp. 253-284, Laboratory for Analytic Sciences, NC State University |
| Date | Oct 2026 |
| Authors | Benjamin K. Johnson, AJ Barea |
| URL | https://ncsu-las.org/2026/10/las-releases-scads-2026-technical-report/ |

**6. Kourai Khryseai (workshop poster)**

| Field | Paste |
| --- | --- |
| Title | Kourai Khryseai: Transparent Human-on-the-Loop Multi-Agent Software Development |
| Publisher | North-East AI Agents Day 2026 Workshop, Jane Street, New York, NY |
| Date | May 2026 |
| Authors | AJ Barea |
| URL | https://openreview.net/forum?id=jdD8sORLLY |

```text
Accepted as a poster. Sole author.
```

Left out on purpose: the paper under review and the MSR 2027 Stage 1 report. Neither is accepted yet. techne and keryx go under Projects.

## 6. Honors & awards (new section)

Add profile section, then Recommended, then Add honors & awards. Strongest first.

**1. HackerRank Orchestrate 2026**

| Field | Paste |
| --- | --- |
| Title | HackerRank Orchestrate 2026: 11th of 1,349 |
| Issuer | HackerRank |
| Date | May 2026 |

```text
Solo entry, top 0.8%. I built Orchestrate Triage, a support-ticket triage agent on the Claude API across three product domains, with corpus-grounded replies, structured tool-call output, prompt-injection defense, prompt caching and the Message Batches API.
```

**2. Best AI Model, AWARE-AI Spring Hackathon**

| Field | Paste |
| --- | --- |
| Issuer | Rochester Institute of Technology |
| Associated with | Rochester Institute of Technology |
| Date | Feb 2026 |

```text
Team entry. A real-time instrument: forearm EMG from the BioRadio streams over Lab Streaming Layer to a random-forest classifier of eight gestures, which plays chords and instruments.
```

**3. Best Presentation, AWARE-AI Fall Hackathon**

| Field | Paste |
| --- | --- |
| Issuer | Rochester Institute of Technology |
| Associated with | Rochester Institute of Technology |
| Date | Oct 2026 |

```text
Team entry. Myo Lever drives a simulated Clearpath Jackal from one forearm: the Myo armband sets speed and steering, and a per-driver EMG classifier reads a deliberate fist as the brake. github.com/ajbarea/myo-lever
```

**4. NSF AWARE-AI National Research Traineeship**

| Field | Paste |
| --- | --- |
| Title | NSF AWARE-AI National Research Traineeship (NRT), AI Software track |
| Issuer | Rochester Institute of Technology |
| Date | Aug 2026 `[check]`: the CV gives only the year |

**5. SCADS Summer Research Scholar**

| Field | Paste |
| --- | --- |
| Issuer | Laboratory for Analytic Sciences, NC State University |
| Date | May 2026 |

```text
Summer research cohort at the Laboratory for Analytic Sciences. The work led to the makesense paper, accepted as an oral at IAAI-27.
```

## 7. Projects: replace the coursework

**Remove all six old entries:** Blockchain Explorer, Control of Mobile Robots, Expense Reimbursement System, Portfolio, Resume, TBD Banking. The blockchain capstone already sits on the USF education entry.

**Add these five**, strongest first:

**makesense**: associated with NC State; contributors Ben Johnson, Jacob Tarosky, Jewel Padilla; link https://doi.org/10.5281/zenodo.24537544

```text
An MCP server that checks and logs every query an AI coding agent runs against an analyst's data stores, with policy checks that can't be disabled. Ungated red-team probes fell from 6 of 8 to 0 of 10, and the paper is accepted as an oral at IAAI-27.
```

**sphragis**: associated with RIT; link https://github.com/ajbarea/sphragis

```text
The open study harness behind my MSR 2027 registered report. It pseudonymizes public code review from Gerrit and GitHub at ingestion and trains and scores LoRA adapters on Slurm GPU clusters.
```

**techne**: link https://ajbarea.github.io/techne/

```text
A Claude Code plugin marketplace for repository upkeep, adversarial code review, LaTeX and slide builds, and bibliography checks against arXiv and Crossref. Archived on Zenodo: doi:10.5281/zenodo.23330765.
```

**keryx**: link https://ajbarea.github.io/keryx/

```text
Gives Claude Code a voice: it speaks a short gist of each reply, using a local model and local speech synthesis, free. Archived on Zenodo: doi:10.5281/zenodo.23327640.
```

**Velocity-FL**: link https://github.com/ajbarea/velocity-fl

```text
A federated learning toolkit with a Rust core, Python bindings and an MCP server. It runs paper-cited aggregation strategies and simulates attacks at the round and data-pipeline level on PyTorch and Hugging Face models.
```

## 8. Skills

Cut to 17 skills that this profile's own entries show. Pin the first three.

1. Federated Learning
2. AI Agents
3. Software Engineering
4. Large Language Models (LLM)
5. Model Context Protocol (MCP)
6. Claude Agent SDK
7. Parameter-Efficient Fine-Tuning (LoRA)
8. Empirical Software Engineering
9. Machine Learning
10. Python
11. PyTorch
12. Hugging Face Transformers
13. Rust
14. pytest
15. GitHub Actions
16. High Performance Computing (Slurm)
17. Software Architecture (already on the profile; keep it)

| Skill | Shown by |
| --- | --- |
| Federated Learning, PyTorch, pytest, GitHub Actions | InteFL papers and GRA bullets |
| AI Agents, LLM, MCP, Claude Agent SDK | makesense, Ariadne, Orchestrate Triage |
| LoRA, Empirical SE, Slurm | sphragis and the MSR 2027 report |
| Hugging Face Transformers | InteFL dataset loaders, Velocity-FL |
| Rust | Velocity-FL |
| Software Architecture | TA role |

**Delete these live skills:** Large-scale Data Analysis, Project Management, Data Visualization, Problem Solving, WCAG, Algorithms, Data Structures, Vulnerability Research, Software Observability.

## 9. Featured

Pin three items, in this order. Featured holds only posts already on LinkedIn, or links and media.

1. **The 12-01 makesense post**, once it is up (open the post, then "..." and Feature). Its first lines carry the venue and the probe counts.
2. **Link: makesense extended version.** URL `https://doi.org/10.5281/zenodo.24537544`. Title: `makesense: Governed Agentic Sensemaking (IAAI-27, oral)`. Description:
   ```text
   Extended version of our IAAI-27 oral paper. A rule-based server approves every query an AI agent runs. Ungated red-team probes fell from 6 of 8 to 0 of 10.
   ```
3. **Link: Federated Agents talk.** URL `https://ajbarea.github.io/talks/federated-agents/`. Title: `Federated Agents: Coding Agents That Learn Each Company's House Rules Without Its Code Leaving`. Description:
   ```text
   Slides for my PhD research direction, presented at RIT in October 2026.
   ```

Optional fourth: the techne docs site, `https://ajbarea.github.io/techne/`.

---

## Slop check

Run on this file on 2026-11-30, over every paste block, after the cold-reader fixes. Flagged words and patterns came from the sources below: em-dashes; "passionate", "results-driven", "strategic", "specialized", "motivated", "dynamic", "expert", "leadership"; "leverage", "utilize", "facilitate", "delve", "spearheaded", "synergy", "tapestry", "pivotal", "seamless", "cutting-edge", "comprehensive", "transform", "elevate", "empower", "unlock", "journey", "landscape", "thrilled", "humbled", "excited to"; "it's not X, it's Y" and any ", not", "not just" or "rather than" contrast; "governed", "auditable", "state-of-the-art"; arrows; emoji; hashtags. Result: zero hits in the paste blocks, zero em-dashes in the file, no sentence over 40 words, and graphe's `prose_check.py` flags only the word list in this paragraph. Technical terms that match are kept on purpose: "robust aggregation" (the FreqFed method's name), "harness" (a study or agent harness) and "Innovative" (part of the IAAI venue name).

## Sources

Format and wording:
- About is first person and a short forward-looking story, not a pasted CV: NIH OITE, "The biggest mistakes on PhDs' LinkedIn profiles", https://www.training.nih.gov/oite-careers-blog/the-biggest-mistakes-on-phds-linkedin-profiles
- Headline 220 characters, About 2,600, each Experience description 2,000: Unilink, "LinkedIn Character Limits in 2026", https://unil.ink/blog/linkedin-character-limits-2026
- Put the skills, keywords and titles of the roles you want into About: Texas Tech Career Center, "LinkedIn About Section" (2024), https://www.depts.ttu.edu/careercenter/International_resources/LinkedInAboutSection_Updated2024.pdf
- Up to 100 skills on a profile: LinkedIn Help, "Add, remove, or edit skills", https://www.linkedin.com/help/linkedin/answer/a549047
- Up to five top skills tagged under About: Social Media Today, https://www.socialmediatoday.com/news/linkedin-adds-new-ways-for-job-seekers-highlight-key-skills-and-competencies/690461/
- Recruiters filter by skills: LinkedIn Skills on the Rise 2026, as reported by WJLA, https://wjla.com/news/nation-world/linkedins-skills-on-the-rise-abilities-in-demand-for-todays-jobs-market-linkedin-skills-on-the-rise-2026-fastest-growing-skills-for-us-employees

PhD education entry:
- List an ongoing degree with an expected end year, and state its status in the degree or description fields: Resume.io, "Education on online job profiles", https://resume.io/blog/education-on-online-job-profiles
- Doctoral students: put search-critical skills first and list research roles with real titles: UF Career Connections Center, "LinkedIn Profile Guide for Doctoral Students", https://careerhub.ufl.edu/resources/linkedin-profile-guide-for-doctoral-students/
- Naming the advisor in the education entry is common practice (example: a current NYU PhD profile); no official rule found.

Publications:
- Add co-authors with "Add another author"; linked co-authors approve before it shows on their profiles: Cambridge Author Hub, "How to Add Publications to Your LinkedIn Profile", https://www.cambridge.org/authorhub/application/files/5915/0229/2307/How_to_Add_Publications_to_Your_LinkedIn_Profile_Guide.pdf
- Include co-authors, date, venue and a DOI: WisPaper FAQ, https://www.wispaper.ai/en/faq/how-can-i-showcase-my-academic-publications-on-linkedin
- LinkedIn's publication fields (title, publisher, date, authors, URL, description) have no DOI field, so the DOI goes in the URL: Microsoft Learn, LinkedIn publications fields, https://learn.microsoft.com/en-us/linkedin/shared/references/fields/publications

Honors & awards:
- Hackathon wins belong here, with the prize, the year, a one-line project, and the field size for large events: TechTogether, https://medium.com/techtogether/how-to-highlight-your-hackathon-experience-on-your-linkedin-4fae224863e5
- Fields are title, issuer, issue date, associated with and description: Hyperclapper, https://www.hyperclapper.com/blog-posts/linkedin-honors-and-awards-examples
- Name the organizer, keep the best two or three events, and avoid "participated in": Reskilll (2026), https://blogs.reskilll.com/how-to-add-hackathon-experience-resume-linkedin-templates-2026/

Projects:
- Pair each repository link with a sentence on its purpose and stack, never a bare link: Minova (March 2026), https://www.minova.ai/blog/linkedin-profile-add-projects-guide
- Personal projects go in Projects; finished ones can also go in Featured: Resume Worded, https://resumeworded.com/how-to-add-projects-to-linkedin-key-advice

Featured:
- Pin two to six items that match the role you want; only posts already on LinkedIn, or links and media, can be featured: CareerBldr (2026), https://careerbldr.com/blog/linkedin-featured-section-tips/ and LinkedIn Help, https://www.linkedin.com/help/linkedin/answer/111587
- Academics: pin the best posts, key publications (open-access versions) and talks: LinkedIn Preview, "LinkedIn for Academics and Researchers (2026)", https://linkedinpreview.com/blog/linkedin-for-academics-researchers-2026

What reads as AI-generated:
- "It's not X, it's Y", dense em-dashes, emoji bullets, announcement openers ("thrilled to announce"), buzzwords with no data, uniform polish: Hiration, "Is AI writing your LinkedIn profile and posts hurting you?", https://www.hiration.com/blog/ai-slop-linkedin/
- Words such as delve, tapestry and pivotal, rule-of-three lists, and em-dashes for emphasis (Wikipedia's "Signs of AI writing" guide): TechCrunch, https://techcrunch.com/2025/11/20/the-best-guide-to-spotting-ai-writing-comes-from-wikipedia/ ; triads at about four times the human rate: Pangram, https://www.pangram.com/signs-of-ai-writing
- A smooth paragraph with no sentence that could belong only to you; recruiters scan for about 7 seconds and skip buzzwords: CPA Practice Advisor (April 2026), https://www.cpapracticeadvisor.com/2026/04/02/the-overly-polished-linkedin-profile-problem-why-authenticity-beats-optimization/180796/ and Career Enlightenment (2026), https://careerenlightenment.com/describe-yourself-on-linkedin-2026
- LinkedIn's own overused-word lists lead with "specialized", "leadership", "passionate", "strategic" and "motivated": CBS News, https://www.cbsnews.com/news/linked-in-resume-tips-buzzwords/
- No source found that LinkedIn penalizes a specific word list; the risk is with readers.

What persuades research labs and AI teams:
- Anthropic's 2026 research-engineer postings ask for strong Python engineering, shipped empirical research, and clear reasons for design choices: Anthropic careers, https://www.anthropic.com/careers/jobs/4616971008
- PhD profiles that persuade industry name concrete outcomes and skills, not a research statement: NIH OITE (above) and UF doctoral guide (above).
