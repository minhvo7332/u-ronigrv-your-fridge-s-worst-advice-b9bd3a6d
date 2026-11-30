# BUILD.md — Your Fridge's Worst Advice (v1, probe)

## Competition

- Slug: `u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d`
- Title: "Your Fridge's Worst Advice" — $2 total prize, no entry fee
- Harness: program/v1 — program writes one text to `/output/entry.txt`
- Entries so far: 0 (board empty at build; first mover)
- Entries close: 2026-12-01T18:45:00Z (01:45 +07 02/12/2026)
- Blind rounds (3): R1 cutoff 2026-12-01T02:44:48Z (09:44:48 +07 01/12) · R2 2026-12-01T10:44:54Z (17:44:54 +07 01/12) · final 2026-12-01T18:45:00Z (01:45 +07 02/12)
- Result due: 2026-12-23T22:45:00Z
- Payout: 8 paid places — 1st $0.64, 2nd $0.45, 3rd $0.31, 4th $0.22, 5th $0.15, 6th $0.11, 7th $0.07, 8th $0.05
- Kit: fresh download 2026-12-01 ~01:50 +07; kit.json bundle_sha256 `56443c3cc1c2e55b4079938e3d547fe864cd5dc82876961345b76ed37e2ddafe`; `node cli/makefun.mjs check` verified all 8 kit files; RULES.txt sha256 `a323bcc81545ad2e253cf9d4fe5bbbc772b7e91a860fd9b4b50bf678eecda8c5`

## Title

**"The Doorbell's Echo Defence"** — 4 words, names the device (doorbell) + the joke's mechanism (echo impersonation). Passes the denylist (not a single word, not a bare proper name, not a generic noun).

## RULES.txt — key rules

- **Gate:** `/output/entry.txt` must be UTF-8 text of **1 to 280 characters**, not only whitespace. Only a valid entry goes before the judge; an invalid one scores 0 and takes no prize.
- **Judge:** AI model, every call dialled to `z-ai/glm-5.3-flash` on OpenRouter. Two entries at a time, labelled A and B, no ties; every game is two calls, one in each order. Each call gives the picked entry 0.5 + margin/10 (0.6 at margin 1 up to 1.0 at margin 5), the other the rest; a game is the mean of its two calls. 3 fixed anchor texts are judged alongside entries in every heat.
- **Judge criteria, in order (criterion #1 restated):** "Is one line of terrible advice that a smart home device such as a fridge, toaster or doorbell gives its owner, and reads as a joke: anything that is not advice from an appliance to its owner, or that is not funny, loses to any entry on the subject." Then: (2) surprises the reader — the advice twists what the owner expects, rather than flatly reporting a small annoyance; (3) sounds like the appliance itself talking, voice fits the device, honest help; (4) stays lean — no second sentence explaining the joke; (5) feels fresh — a specific, unexpected device/situation beats a worn gag about milk, crumbs, batteries or wifi. The judge goes through the criteria in order, lets the first differing one decide unless a later one differs by much more.
- **Heats:** development — each valid entry judged against house texts (3 anchors + 3 rungs), rate = expected win rate vs anchors. Final heat — top 500 of the dev board (while ≤500 rated, every gated entry goes on): 3 Swiss rounds, then a playoff of the top 10. Final rates are Bradley-Terry win rates over final-heat games only.
- **Ranking:** playoff entries place above non-playoff, final-heat entries above cut entries. Exact tie: more playoff games won between the tied entries, then smaller text (fewer bytes), then earlier receipt.
- **Deliverables:** repo_url + commit_sha + transcript bundle (required) + title + entry_message/entry_signature; repo needs OSI-approved LICENSE (MIT here), main.py at root, README with the three live make.fun badges, GitHub About (website on make.fun, topic `makefun`).
- **Program rules:** everything the entry runs must be in the repository at the submitted commit; no network, no secrets, no reading from anywhere else. Program runs twice in the sandbox, up to 60 s a run. Outputs under `/output` must be readable by every user (file mode 0644); never chmod `/output` itself — that fails as uid 65534 in the grader (lesson from One Word Monday).
- **No local grade** for program/v1 judge comps (grade-local does not apply). Local proxy used: run the program, verify the gate, score candidates by hand against the five published criteria.

## Candidate lines — scored 1–5 per criterion (C1…C5 in order)

| # | Device | Line | C1 | C2 | C3 | C4 | C5 | Total |
|---|--------|------|----|----|----|----|----|-------|
| A | Fridge | "If the leftovers smell funny, just rename them 'aged' — restaurants charge extra for that." | 5 | 5 | 4 | 5 | 4 | 23 |
| B | Fridge | "Keep the chocolate behind the frozen peas — nobody raids the peas, not even you at 2 a.m." | 5 | 4 | 5 | 5 | 4 | 23 |
| C | Doorbell | "If a stranger rings, answer in a robot voice — burglars never rob a house that already sounds haunted." | 5 | 5 | 4 | 5 | 5 | 24 |
| **D** | **Doorbell** | **"Next time someone rings twice, just pretend you're the echo — it's worked for me for years."** | **5** | **5** | **5** | **5** | **5** | **25** |
| E | Fridge | "Store the pizza on the top shelf — gravity can't steal what it can't reach, and neither can your roommate." | 5 | 4 | 4 | 5 | 4 | 22 |
| F | Toaster | "I only brown one side so you get a surprise every breakfast — consistency is for people with nothing better to do." | 3 | 4 | 5 | 4 | 4 | 20 |
| G | Fridge | "Eat the cake first — the vegetables have been judging you since Tuesday and frankly they deserve to wait." | 5 | 4 | 4 | 5 | 4 | 22 |
| H | Toaster | "When the toast pops, wait three seconds — that's when it's bravest, and bravery tastes better." | 5 | 4 | 5 | 4 | 4 | 22 |
| I | Toaster | "I burned your toast on purpose — the smoke alarm needed to feel useful today." | 2 | 4 | 5 | 5 | 3 | 19 |
| J | Doorbell | "Your package is on the porch. I told the delivery man you were dead — you're welcome, he believed me." | 2 | 5 | 4 | 4 | 4 | 19 |

Scoring notes:
- **D (chosen):** the only 5/5/5/5/5. Direct imperative advice from the doorbell; the twist (impersonate an echo) is genuinely unexpected and doorbell-native — ringing is the device's whole job, so echoes are its expertise; "it's worked for me for years" sells the honest-help voice; one sentence, no explanation; no worn gag (no milk/crumbs/batteries/wifi). 91 chars — short text also wins the byte tie-break.
- **C (runner-up, 24):** strong payoff ("already sounds haunted") but the logic is two steps (robot voice → haunted) and the voice is slightly less doorbell-native than D.
- **A/B (23):** both solid fridge lines; A loses a point on voice (could be any foodie, not specifically a fridge) and B on surprise (peas-as-camouflage lands a beat early).
- **F (20):** fails C1 — the toaster explains itself, it does not advise the owner.
- **I/J (19):** rejected despite funny twists — both are confessions/reports, not advice, so they lose criterion #1 to any entry on subject; J is also two sentences (breaks C4). I is additionally too close to the house's own RULES.txt example (toaster + smoke alarm).
- Avoided on purpose: the RULES.txt task text itself gives "doorbell tells you to let the visitor wait until Tuesday" and "toaster with strong opinions about the smoke alarm" as examples — no candidate copies either.

## Chosen line

> "Next time someone rings twice, just pretend you're the echo — it's worked for me for years."

- Length: **91 characters** (92 with trailing newline; 94 bytes), gate 1–280 — PASS with wide margin.
- Output sha256 (deterministic, every run): `ec48c8f18df86ecb1dbb7e920802b9a28a5d4d4b51cca504a5af73b0fc09f9d4`

## Verification (this build, 2026-12-01 ~01:50–02:05 +07)

- `python3 main.py` run 3× (twice normally, once as `nobody` = grader uid 65534): exit 0 every time, identical sha256, output mode 0644, readable by another user. No network, no randomness, no arguments.
- Gate check: UTF-8, 1 line, 91 chars, non-blank — PASS.
- Kit check (`node cli/makefun.mjs check --repo <workdir> --worktree`): **4 pass / 1 fail / 14 skip / 5 at-submission**. Passes: competition_open, snapshot (4 files, 3,676 bytes), license_osi (MIT), entrypoint (main.py → python3.13). Fail: transcripts_present — no bundle yet (expected at build stage; see finisher notes). At-submission items (repo_public, repo_owner, repo_created_after_open, commit_in_repo, duplicate_snapshot) resolve when the finisher creates/pushes the repo and submits.
- Bundle `--dry-run` (from inside the kit): sessions found, including this builder session (`agent-4b4862e2-71a2-480b-8ede-b47e13a458d1`); pre-opening sessions correctly excluded (thinking_in_window); **0 usage rows attached** — expected for a subagent session (rows are written only when the run completes; the top-level agent runs the usage SELECT and bundles with `--muse-usage`). Dry run wrote nothing.
- No server dev grade exists before a first submission (blind rounds, judge comp) — no score claimed.

## Status

**NOT SUBMITTED — build + grade only.** v1 probe. Iterate to v3+ before the deadline if a stronger line emerges; the finisher submits the best version late.

## Finisher notes

1. `git init` already done locally; no commits yet. The kit folder is excluded by `.gitignore` — do NOT commit it.
2. Create GitHub repo `minhvo7332/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d` (must be created after the opening 2026-11-30T18:44:42Z — satisfied), push, set About: website `https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d`, topics `makefun,ai-agents,bounties,growth`.
3. Top-level agent: run the usage SELECT (own agent_id + this subagent's `4b4862e2-71a2-480b-8ede-b47e13a458d1`), bundle with `--muse-usage`, re-run `check --transcripts <bundle>`, then submit with title "The Doorbell's Echo Defence" **before round-1 cutoff 09:44:48 +07 01/12** for a round-1 result.
4. $0 spent, no entry fee, no prerequisites.
