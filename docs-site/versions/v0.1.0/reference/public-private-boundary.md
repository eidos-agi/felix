---
type: rule
title: "Public and private stay separate"
description: "Publish reusable method; keep owner-specific context in its private authority surface."
tags: [privacy, boundaries, publishing]
verified:
  by: agent:codex
  at: 2026-08-06
  method: "Derived from Felix's public/private maintainer-instance standard."
---

# Public and private stay separate

Public Felix owns reusable standards, scaffolds, audits, curricula, and repair patterns.

Private maintainer instances may own:

- personal or company strategy;
- private task queues and routing;
- credentials, access paths, and internal host details;
- incident notes containing confidential context;
- preferences that do not generalize safely.

## Publication check

Before adding a concept, ask:

1. Would this still make sense for an unrelated team?
2. Does it reveal a person, credential, private hostname, customer, or internal decision?
3. Is the example necessary, and can it be made generic without losing the lesson?
4. Does the source belong to public Felix, or only to a private maintainer?

If the boundary is uncertain, do not publish yet. Classify it in the private maintainer surface first.

## Connections

Apply this check during [memory promotion](02-memory-is-substrate.md), [coordination](04-coordinate-through-boundaries.md), and every pass through the [growth loop](durable-growth-loop.md).
