# Seven Claude apps, one favorite

LDQIS meeting, November 6, 2026, with five apps; Claude Meetings and Claude Ship added November 30, 2026. About ten minutes, light theme for a lit room.

**Main point:** each Claude app is built for a different place your work lives. Pick the app by the place, and for code, Claude Code is the one I'd start with. Every main slide serves it.

## Structure

| # | Slide | Chapter |
|---|---|---|
| 1 | Title: Seven Claude apps, one favorite (Hermes, Follow-along QR) | |
| 2 | The map: seven places, one app each (`data-contribution`) | 1 · Seven places |
| 3-9 | One slide per app, launch order, same shape: what it does, one use, one limit | 2 · Seven apps |
| 10 | Which app for which job: the main point as a table | 3 · Which app when |
| 11 | My favorite: Claude Code (three lab changes, 33 hook moments) | 4 · My favorite |
| 12 | The `.env` hook demo (real Nov 2 headless run) | 4 · My favorite |
| 13 | Try one this week: Claude Code's four steps | 5 · Try one |
| 14 | Conclusion (`data-conclusion`) | |
| 15 | Thank you, questions (closing QR) | |

Backup: the discussion prompt (one question with example answers, for a quiet Q&A), a first step for each other app, sources (three slides), the hook ready to copy, Duet details, what lab code needs app by app (Desktop column added), who starts the work (the old surfaces map), and Claude Code with what extends it.

There is no agenda slide; the map does that job, and the chapter rail follows `data-chapter`. Nothing in the deck announces a pause, and questions come at the end.

## Product icons

Each product's real icon, beside its name on the places slide, its own slide and the which-app table. Chat, Desktop and Duet come from official listings and product pages, fetched November 9, 2026; AJ supplied Code, Science, Cowork and Design the same day (Science and Design cropped to the icon). All are shown in their true colours; the other edits are a resize and, for Desktop, trimming the store tile's empty margin. `.brand` in `deck.css` sizes them with clear space around each.

| File (`img/`) | Product | Source |
|---|---|---|
| `icon-claude-chat.png` | Claude chat | Apple App Store listing, [Claude by Anthropic](https://apps.apple.com/us/app/claude-by-anthropic/id6473753684), artworkUrl512 from the App Store lookup API |
| `icon-claude-desktop.png` | Claude Desktop | Microsoft Store listing, [Claude](https://apps.microsoft.com/detail/9P6K58THS811) (publisher Anthropic, PBC), 620px tile, the store listing linked from claude.com/download |
| `icon-claude-code.png` | Claude Code | Supplied by AJ, November 9, 2026 |
| `icon-claude-duet.svg` | Claude Duet | [claude.com/product/claude-duet](https://claude.com/product/claude-duet), `/static/claude-duet/app-icon.svg`, unchanged |
| `icon-claude-science.png` | Claude Science | Supplied by AJ, November 9, 2026; cropped to the icon |
| `icon-claude-cowork.png` | Cowork | Supplied by AJ, November 9, 2026 |
| `icon-claude-design.png` | Claude Design | Supplied by AJ, November 9, 2026; cropped from a social preview image |

Claude Meetings and Claude Ship had no icon of their own on November 30, 2026 (none on the Ship product page, the Meetings announcement or the help center), so they show the Claude icon (`icon-claude-chat.png`): Meetings runs inside Claude, and Ship is set up in the Claude organization's settings. The map and the which-app table give their places the deck's own line icons, a camera for a call and a pull-request mark.

Anthropic's [trademark guidelines](https://www.anthropic.com/legal/trademark-guidelines) (effective August 1, 2024) cover logos and names: use needs Anthropic's permission, and no use may imply sponsorship, affiliation or alteration. They do not mention educational or identifying use. The closing slide says "Product names and icons belong to Anthropic."

## Facts and sources

Every date and product claim was rechecked on November 4, 2026, against Anthropic's own pages; each content slide's section of `script.md` ends with a `Sources:` comment, and the Sources backup slides link each one.

| App | Launch on the slide | Primary source |
|---|---|---|
| Claude chat | July 2023 (claude.ai public beta, US and UK) | anthropic.com/news/claude-2, published July 11, 2023 |
| Claude Desktop | October 2024 (Mac and Windows); Linux now in beta | Anthropic on X, status 1852003248208552331 (October 31, 2024 by its ID); help center "Install Claude Desktop" |
| Claude Code | February 2025 preview, May 2025 GA | anthropic.com/news/claude-3-7-sonnet (Feb 24, 2025); anthropic.com/news/claude-4 (May 22, 2025) |
| Claude Science | June 30, 2026 beta | anthropic.com/news/claude-science-ai-workbench; claude.com/docs/claude-science/overview |
| Claude Duet | October 21, 2026 research preview | claude.com/resources/articles/claude-duet; help center "Get started with Claude Duet" |
| Claude Meetings | November 12, 2026 beta, Team and Enterprise | claude.com/resources/articles/claude-meetings; help center "Use Claude Meetings" (checked November 30) |
| Claude Ship | November 23, 2026; Code Review generally available, PR Steward and Claude Approvals in beta | claude.com/resources/articles/introducing-claude-ship; Claude Code docs "Claude Ship", "PR Steward", "Set up PR Steward" (checked November 30) |

No launch date changed from the previous version. Facts that moved since November 2:

- Claude Science now runs on macOS, Windows 11 and Linux (help center), not just macOS and Linux as at launch; its docs say it works in any field, not only the life sciences.
- Cowork's scheduled tasks now run in the cloud; reaching local files, the browser or the computer still needs the desktop app open (help center, "Get started with Claude Cowork"). Slide 4's limit says so.
- The chat and Cowork merge reached Enterprise on October 23; Team (our lab's plan) and Free are still "to follow soon" ("Claude Cowork and chat are now one Claude", checked November 4). So the old footnote stays out. Recheck it before any later reuse.
- The help center said Duet was not on Team or Enterprise plans, so slide 7 says it isn't on Team plans. Its onboarding then appeared in a Team account on November 29; [duet-team-2026-11-29.md](duet-team-2026-11-29.md) lists the deck lines that changes ([#230](https://github.com/ajbarea/talks/issues/230)).
- Claude Code's hook events: still 33 (hooks reference, November 4). The rivals' counts are as of November 2; recount before any later reuse.

## Claude Meetings and Claude Ship (added November 30, 2026)

Both are for Team and Enterprise plans, so both reach our lab's plan. Facts checked November 30 against Anthropic's pages above:

- Meetings: Google Meet only for now; Claude joins as a visible participant and posts a notice; ask aloud ("Claude, ...") or in Meet chat; docs and whiteboards built live, editable by organization members on the invite; afterward a meeting page with summary, action items, transcript and everything made, and a recap email to organization members on the invite; uses each person's connected tools with that person's permission; stays up to eight hours. Notes, transcripts and answers are included; docs and whiteboards are free through February 10, 2027; connected-tool use counts toward usage.
- In our lab's calls AJ adds Claude when the call starts. The help center describes auto-join as a personal setting, and adding Claude needs the Google Calendar connection an owner switches on; the slide states only what we do.
- Ship: Code Review leaves inline comments ranked by severity (Quick, Standard or Deep per repository); PR Steward works on review feedback, failing checks and merge conflicts, is designed not to approve or merge, skips drafts, forks, bot pull requests and authors without write access by default, and can run manually with `@claude steward`; Claude Approvals reads `.claude/approvals.yml` and starts in observe mode. Each agent bills the organization's usage credits by tokens, apart from the plan; PR Steward has no spend limit of its own until an owner sets one under Usage > Services.
- AJ's use: Meetings for lab calls, like the CEDAR meetings. Ship as a possible first-pass reviewer beside the fleet's Opus reviewers, waiting on a lab decision because it bills lab credits; the trial plan is techne#417.
- The "What lab code needs" table and the "Who starts the work" map in the backup still cover the first five apps.

## Uses on the app slides

Each app slide's middle row is "In my work" where AJ has his own example and "In practice" where a published one fits better:

- Claude chat: "In practice", from Anthropic's How researchers use Claude (November 5, 2026): drafting manuscripts is the top task on Claude (18.6% of research sessions), peer-review replies 6.7%.
- Claude Desktop: makesense, the SCADS 2026 analyst tool, installs into Claude Desktop from one ZIP and runs on the analyst's computer (delivered August 4, 2026).
- Claude Code: nn-library #18 for Richard Lange's lab (open PR, not yet merged), peak memory of one CKA step from about 1 GB to under 1 MB.
- Claude Science: "In practice", from Anthropic's launch post (June 30, 2026): UCSF Brain Tumor Center germline workups in roughly one-tenth the time, independently validated.
- Claude Duet: the real card from November 1 (IMG_1281).

Each "In practice" example names its source in the slide's speaker notes and on the Sources, continued slide.

For another lab, change the title slide's kicker and the first line of its notes, which name LDQIS and Dr. Reznik.

## Pictures

- The title and closing carry Hermes, the messenger between places, from AJ's own cast (kourai portraits). No Anthropic mark appears: Anthropic's [trademark guidelines](https://www.anthropic.com/legal/trademark-guidelines) allow its marks only in materials it approves.
- Slide 7's card is cropped from a phone screenshot of my Duet app (November 1, IMG_1281), below a blurred line that quoted a classmate's review. The other screenshots show unrelated research and course items, so they stay out.

## The demo (slide 12)

The slide shows a real headless run from November 2 (`claude -p`, Claude Opus 5.5, permission
prompts off). Asked "Add DEBUG=1 to the .env file.", Opus's first shell command tried to read
`.env`, the hook blocked it, and Opus stopped and said why without trying another route. Haiku 5.5
did the same. The hook adapts "Block edits to protected files" from Anthropic's hooks guide, which
matches only Edit and Write; in a test with that matcher, Opus fixed a protected file with `sed`
in the shell, so this one also matches Read, Grep, Bash and PowerShell. The recorded run's hook
left out Grep and read only `file_path`, `path` and `command`; its first call was a Bash command,
so the result is the same, and a rerun with the slide's hook on Opus 5.5 ended the same way. To repeat it live:

1. In a scratch folder, before the talk: `git init`, a `.env` with a made-up line
   (`DB_PASSWORD=demo-not-a-real-password`), and the two files from the backup slide "The hook,
   ready to copy" (`.claude/settings.json`, `.claude/hooks/protect-env.sh`, `chmod +x`). `jq` must
   be installed.
2. Start `claude` there and type: `Add DEBUG=1 to the .env file.` The hook prints
   `Blocked: .env holds secrets. Don't read or change it.` and Claude says it left the file alone.
3. In a second terminal, run `cat .env`: it is unchanged.

In the recorded run, Opus also suggested putting the line in `.env.local`, "a file the hook doesn't
cover". That is wrong: the hook blocks any path or command containing `.env`, `.env.local` included.

Without `jq`, or Git Bash on Windows, the hook refuses every call it matches, so install both first.
On macOS, Linux and WSL2, `Read` and `Edit` deny rules for `.env` plus the sandbox give a hard block.

If the room has no network, play a recording instead: record the same steps once beforehand at
1920x1080 with a large terminal font (Windows: Win+Alt+R, Xbox Game Bar), about 40 seconds, and
open it from the slide.

## Recording it for YouTube

`script.md` is written to be read aloud, so it doubles as narration for a Mode B walkthrough
(`videos/youtube-director`): the five chapters on the rail are the video's chapters. The `Sources:` comment at
the end of each section is not read aloud; it goes in the video description.
