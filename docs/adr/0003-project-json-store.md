# ADR-0003: One gitignored JSON file inside the project

- Status: Accepted (2026-12-08, Oleg Kalysh)

## Context
Accepted items must reach later sessions, with scope and expiry controlled by the plugin.

## Considered options
- A plugin-owned JSON file in the project, gitignored.
- `CLAUDE.md` and `.claude/rules/` with a side file.
- A committed store, or a store in the home folder.

## Decision
`<project>/.claude/never-say-it-twice/memory.json`, with a `version` field and a `.gitignore` of `*` in that folder.

## Consequences
- The project's own `.gitignore` is not edited.
- Teammates, fresh clones and sessions without the plugin get none of the rules.
- Concurrent sessions can race; writes are atomic, last one wins.
