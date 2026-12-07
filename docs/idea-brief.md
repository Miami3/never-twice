---
status: Draft
owner: "Oleg Kalysh"
updated_at: "2026-12-08"
depth: "medium"
---

# Idea brief — never-say-it-twice

## 1. Raw idea

> when I am working on a project with multiple sessions it is annoying to repeat the tasks, practices, rules in every session. So I want to build a Claude code plugin with persisted and consisted memorize ability so each new session within the same project already has a set of guides, rules, laws and practices we agreed in previous sessions.

## 2. Problem

- owner-reported: across several sessions on one project, tasks, practices and rules have to be repeated each time.
- Desired outcome (owner-reported): each new session in the same project already has the guides, rules and practices agreed in earlier sessions.
- Owner decision: "tasks" means recurring how-tos (for example how to run tests or release), not unfinished work.
- source-verified (README, "The six jobs"): the entry is scored on remembering what was agreed and why, ending stale rules, applying a rule only where it belongs, learning from failures, keeping instructions clean, and blocking a rule that keeps being broken.

## 3. Users

- owner-reported: a developer who works on one project over multiple Claude Code sessions.
- source-verified (README): challenge judges, who run the plugin on a project the owner has not seen, with none of the owner's setup, and accept every change it proposes.

## 4. Why now

source-verified (README, "Rules reminder"): hackathon submission deadline Wed 9 Dec 2026, 09:00 CET. Owner-reported: 6 to 12 hours available for building.

## 5. Out of scope

- Tracking unfinished work or handoff notes between sessions (owner decision: not part of "tasks").
- Saving rules silently, and saving only by command (owner chose notice-then-propose).
- Sharing stored rules with teammates or fresh clones (consequence of the gitignored store, accepted).
- Extensions beyond the six jobs (not planned within the time budget).

Constraints to preserve (source-verified, README):
- Claude Code only; the plugin lives in `solution/`; solo; plain code, any network call explained in the README.
- Nothing kept between sessions may hold a secret.
- No client code or data in the repo, video or examples.
- The submission also needs a README, a demo video of up to 3 minutes, the work log and unrewritten git history; only `main` is scored.

## 6. Risks

Weakest consequential assumption first. Critique was inline, not independent.

1. assumption: the plugin can tell a lasting agreement from a one-day remark well enough that proposals are useful. Not tested. The person's accept or reject step limits the damage of a false positive, not of a missed agreement.
2. assumption: all six jobs fit, in thin form, into 6 to 12 hours. Not measured; several may be fragile.
3. A secret could be captured into the store. The gitignore lowers the chance of publishing it but does not satisfy the "never keep a secret" rule.
4. Stored rules reach a session only through the plugin's hooks; if a hook fails or the plugin is absent, they are missing. Teammates and fresh clones get none. Accepted by the owner.
5. Two places hold rules (the store and `CLAUDE.md`) and can drift apart.

| Claim / question | Class | Source | Finding / limit |
|---|---|---|---|
| Agreements must be captured from passing remarks | source-verified | README, "The six jobs" | Command-only capture would not meet it |
| The person accepts proposed changes in the final round | source-verified | README, "Rules reminder" | Does not say how often proposals may appear |
| `.claude/rules/` with `paths` loads on Read, Write or Edit of a matching file | source-verified | https://code.claude.com/docs/en/memory, inspected 2026-12-08 | Alternative not chosen; does not cover task- or moment-based scope |
| Claude's auto memory is off when the plugin is tried | source-verified | `try-plugin`, final command | The plugin cannot rely on it |
| Repeating rules across sessions is annoying | owner-reported | interview | No specific incident or frequency collected |

## 7. Recommendation

Owner-accepted direction:
- The plugin notices agreements and recurring how-tos in normal work and proposes them; nothing is saved without acceptance.
- Accepted items live in the plugin's own store, inside the project and gitignored, and are brought back through the plugin.
- When a `CLAUDE.md` line is stale or contradicted, the plugin proposes changing that line.
- All six jobs in their simplest form, remember-and-recall first, blocking last.

Intended result: a later session in the same project follows an earlier accepted agreement without being told again.

Major tradeoff: full control over when a rule is shown, at the cost of building all loading and of rules not working without the plugin.

Rejected alternatives:
- Storing rules in `CLAUDE.md` and `.claude/rules/` with a side file (proposed by the interviewer; the owner chose a plugin-owned store).
- A committed store (leak risk) or a store outside the project (less visible).
- Four jobs only, or remember-and-recall only (leaves scored jobs unaddressed).
- A detection prototype before specifying (the owner chose to test it early in the build).

Outcome: ready-for-specify

Next action: `/sdd:specify never-say-it-twice`, with detection as the first thing tried during the build.

## 8. Open questions

| Unknown | Consequence | Blocking | Verification action | Owner |
|---|---|---|---|---|
| How reliably can lasting agreements be detected? | Noisy or missed proposals | nonblocking | Try real passing and one-day remarks on a sample project early in the build | Oleg Kalysh |
| How are secrets kept out of the store? | A leaked secret scores 0 | nonblocking for specify, must be settled before release | Specify it as a requirement and test with fake keys | Oleg Kalysh |
| Does blocking a repeatedly broken rule need its own acceptance, and what counts as "keeps getting broken"? | Unexpected blocks, or none | nonblocking | Decide during specify | Oleg Kalysh |
| Does the store need to survive a fresh clone for the judging run? | Recall could fail if judges re-clone between sessions | nonblocking | Ask in #hackathon-2026 | Oleg Kalysh |
