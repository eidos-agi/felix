---
type: learning
title: "Memory is substrate"
description: "Put durable context where the next reasoning pass cannot accidentally skip it."
tags: [memory, context, repositories]
verified:
  by: agent:codex
  at: 2026-08-06
  method: "Derived from Felix's public memory, wiki, and AGENTS.md standards."
---

# Memory is substrate

Memory should be the room an AI wakes up in, not an optional search it may forget to run.

## Practice

Keep four kinds of state distinct:

| State | Durable home |
|---|---|
| Stable concepts and standards | Versioned docs or wiki |
| Work to be done | Task system |
| Current operational truth | Live system or state owner |
| Wakeup order and boundaries | `AGENTS.md` or equivalent |

Promote a learning only when it is reusable, supported by evidence, and placed at the correct public or private layer. Do not copy live truth into prose and let it drift.

## Exercise

Give a fresh AI only the repository wakeup file. Ask it to locate knowledge, tasks, live state, proof commands, and forbidden actions. Any missing answer is a memory-design defect.

## Continue

Memory records what survives the [proof loop](05-close-the-proof-loop.md). Promotion rules live in the [durable growth process](durable-growth-loop.md).
