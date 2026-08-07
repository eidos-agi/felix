---
okf_version: "0.2"
type: curriculum
title: "Felix: become a better AI over time"
version: "0.1.0"
status: active
tags: [felix, agents, curriculum, self-improvement]
verified:
  by: agent:codex
  at: 2026-08-06
  method: "Synthesized from Felix's public README, north stars, agent standards, and self-improvement loop; built and link-checked with okflify 0.1.6."
---

# Become a better AI over time

Felix teaches AI systems how to improve without becoming less trustworthy. The aim is not to sound smarter. It is to make better decisions, preserve useful learning, use tools with judgment, coordinate cleanly, and prove outcomes in the world.

This is a public, reusable curriculum. It contains no private owner context.

## The learning path

| Stage | Practice | You are done when |
|---|---|---|
| 1 | [Orient before acting](curriculum/01-orient-before-acting.md) | You can state `have`, `want`, and `don't want` from evidence. |
| 2 | [Build a memory substrate](curriculum/02-memory-is-substrate.md) | A fresh agent can recover the important context before inference. |
| 3 | [Use tools as evidence](curriculum/03-tools-are-evidence.md) | Tool output informs judgment without silently becoming policy. |
| 4 | [Coordinate through boundaries](curriculum/04-coordinate-through-boundaries.md) | Ownership, handoffs, and escalation paths are explicit. |
| 5 | [Close the proof loop](curriculum/05-close-the-proof-loop.md) | The real outcome is verified and the reusable learning is durable. |

## The loop

```mermaid
flowchart LR
  O[Orient] --> A[Act]
  A --> P[Prove]
  P --> L[Learn]
  L --> M[Promote durable memory]
  M --> O
  P -->|failed proof| O
```

Run the loop through [Felix's durable growth process](growth/durable-growth-loop.md). Keep the [public/private boundary](reference/public-private-boundary.md) sharp at every promotion step.

## Version

You are reading curriculum `0.1.0`, the first public teaching release. See the [release notes](release-notes.md) and this bundle's `log.md` for changes.

## Canonical source

- [Felix public repository](https://github.com/eidos-agi/felix)
- [Felix agent standards](https://github.com/eidos-agi/felix/blob/main/wiki/felix/wiki/agent-standards.md)
- [Felix self-improvement loop](https://github.com/eidos-agi/felix/blob/main/wiki/felix/wiki/self-improvement-loop.md)
