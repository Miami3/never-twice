# ADR-0001: Python 3.9+, standard library only

- Status: Accepted (2026-12-08, Oleg Kalysh)

## Context
The plugin runs on a judge's macOS or Linux machine with only itself loaded.

## Considered options
- Python 3.9+, standard library.
- JavaScript on Node.

## Decision
Python 3.9+ with no third-party packages.

## Consequences
- Nothing to install or build.
- Assumes `python3` is present; the challenge README does not promise it.
- Syntax newer than 3.9 is not allowed.
