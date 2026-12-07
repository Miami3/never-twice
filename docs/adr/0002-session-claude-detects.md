# ADR-0002: The session Claude detects agreements; thin hooks over one core

- Status: Accepted (2026-12-08, Oleg Kalysh)

## Context
Agreements are made in passing and must be noticed and proposed.

## Considered options
- The Claude already in the session notices and proposes, guided by the plugin.
- A hook calls a separate model to detect them.

## Decision
The session Claude does the judging. Hooks are thin adapters; storage, scope, expiry, secret checks and blocking are plain code in one core package.

## Consequences
- No extra delay, usage or network calls.
- Detection quality depends on Claude following the guidance, and is harder to test.
