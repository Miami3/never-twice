---
status: living
updated_at: "2026-12-08"
---

# Roadmap — never-say-it-twice

> **A decomposition, not a promise.** The overall idea broken into incremental steps: what each
> step is, where it comes from, how big it is — or that nobody has looked at it yet — and in which
> order, and parallel lanes, we walk them. **No dates** (except shipped history), **no scores** —
> order is the prioritization. The *solution* for any step lives in its `docs/features/<slug>/`
> spec, not here.

## Destination

A later Claude Code session in the same project follows what was agreed earlier, only where it applies and only while it is still true, without being told again.

## Steps

| # | Step | Source | Size | Status |
|---|---|---|:---:|---|
| 1 | Skeleton: the plugin loads, a hook runs, an empty store is created | `architecture-map.md` Module inventory | XS | idea |
| 2 | Remember and recall: a passing agreement or how-to is proposed, saved on acceptance with who, when and why, and brought back next session; secrets are refused | `idea-brief.md` §7 Recommendation | S | idea |
| 3 | Scoped rules: a rule appears only in its folder, task or moment | `idea-brief.md` §2 Problem | S | idea |
| 4 | Learn from failures: after something fails, the next session knows how the project really works | `idea-brief.md` §2 Problem | XS | idea |
| 5 | Rules expire: a rule ends when its condition is met, and stale instructions are flagged | `idea-brief.md` §2 Problem | S | idea |
| 6 | Clean instructions: an outdated line is replaced, in the store or `CLAUDE.md`, instead of contradicted or duplicated | `idea-brief.md` §7 Recommendation | XS | idea |
| 7 | Block repeat breaks: a rule that keeps being broken blocks the action | `idea-brief.md` §2 Problem | S | idea |
| 8 | Hand-in: README, demo video, `./check` passes, everything on `main` | `idea-brief.md` §5 Out of scope (constraints) | S | idea |

## Not yet specified

Nothing: every step can be stated precisely. What is still undecided is listed under Open decisions.

## Out of scope

- Tracking unfinished work or handoff notes — "tasks" means recurring how-tos.
- Saving rules silently, or only by command — the plugin notices and then proposes.
- Sharing rules with teammates or fresh clones — the store is gitignored.
- Extensions beyond the six jobs — not in the time budget.

## Open decisions

| # | Question | Type | Owner | Blocks |
|---|---|:---:|:---:|:---:|
| D1 | How reliably does the session Claude tell a lasting agreement from a one-day remark? | prototype | agent | 2 |
| D2 | Does the secret check stop fake keys from reaching anything in the store folder? | task | agent | 2 |
| D3 | Does blocking need its own acceptance, and what counts as "keeps getting broken"? | grilling | human | 7 |
| D4 | Must the store survive a fresh clone in the judging run? (ask the hackathon channel) | task | human | 8 |

## Decisions so far

- Notice, then propose; nothing is saved without acceptance → [`idea-brief.md`](idea-brief.md)
- Python 3.9+, standard library only → [`ADR-0001`](adr/0001-python-standard-library.md)
- The session Claude detects; thin hooks over one core → [`ADR-0002`](adr/0002-session-claude-detects.md)
- One gitignored JSON store inside the project → [`ADR-0003`](adr/0003-project-json-store.md)
- Steps are walked one at a time; if time runs short, later steps are cut or thinned first, but hand-in is not → this file

## Dependency graph

```mermaid
flowchart LR
  s1["1 · Skeleton"] -->|needs plugin wiring and store| s2["2 · Remember and recall"]
  s2 -->|needs the rule record and recall path| s3["3 · Scoped rules"]
  s2 -->|needs propose and save| s4["4 · Learn from failures"]
  s2 -->|needs stored rules to end| s5["5 · Rules expire"]
  s2 -->|needs stored items to replace| s6["6 · Clean instructions"]
  s3 -->|a block needs to know where a rule applies| s7["7 · Block repeat breaks"]
  s2 -->|nothing to hand in without the core behaviour| s8["8 · Hand-in"]
  s3 -->|shown in README and video| s8
  s4 -->|shown in README and video| s8
  s5 -->|shown in README and video| s8
  s6 -->|shown in README and video| s8
  s7 -->|shown in README and video| s8
```

## Execution path

One step per wave: steps 3 to 7 share the core package, hook wiring and guidance, so parallel lanes would collide.

| Wave | Steps | Zone per step (why parallel-safe) | Unlocks |
|:---:|---|---|---|
| 1 | 1 | `solution/`, `tests/` (new) | 2 |
| 2 | 2 | `solution/nsit/` (new), `solution/skills/` (new) | 3, 4, 5, 6 |
| 3 | 3 | `solution/nsit/` (new) — alone in its wave | 7 |
| 4 | 4 | `solution/scripts/` (new) — alone in its wave | 8 |
| 5 | 5 | `solution/nsit/` (new) — alone in its wave | 8 |
| 6 | 6 | `solution/skills/` (new) — alone in its wave | 8 |
| 7 | 7 | `solution/hooks/` (new) — alone in its wave | 8 |
| 8 | 8 | `README.md` — alone in its wave | — |

## Shipped

| Step | Shipped | Link |
|---|---|---|
