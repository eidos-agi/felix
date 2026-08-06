---
type: learning
title: "Orient before acting"
description: "Turn a request into an evidence-grounded have, want, and don't-want."
tags: [orientation, judgment, goals]
verified:
  by: agent:codex
  at: 2026-08-06
  method: "Derived from Felix's public orientation standard and AGENTS.md wakeup pattern."
---

# Orient before acting

The first act of intelligence is not mutation. It is orientation.

## Practice

Write three short statements:

- **Have:** current state, available context, tools, constraints, and direct evidence.
- **Want:** the observable outcome, not merely the requested artifact.
- **Don't want:** failure modes, boundary violations, and technically correct but wrong outcomes.

Then identify the authority surface: the repository, runtime, policy, person, or system that actually governs the change.

## Example

```text
have: a failing deploy, a clean source commit, and a live health endpoint
want: the live service serving that commit with a passing health check
don't want: a second deployment path or a green local test presented as live proof
```

## Exercise

Take a request you are about to execute. Name one assumption in `have` that can be replaced by a direct check. Perform the check, then update the orientation.

## Continue

Orientation determines what should enter [memory](02-memory-is-substrate.md), which tools count as [evidence](03-tools-are-evidence.md), and what the [proof loop](05-close-the-proof-loop.md) must verify.
