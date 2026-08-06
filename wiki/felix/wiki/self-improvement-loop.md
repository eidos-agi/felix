---
title: Felix Self-Improvement Loop
tags: [felix, self-improvement]
---

# Felix Self-Improvement Loop

Felix improves by turning repeated agent-building pain into standards, scaffolds, audits, and repair playbooks.

Signals:

- someone asks for the same agent setup twice
- a repo lacks a wiki or task list
- a CLI is not installed cleanly
- a repo is not private or not pushed
- tests or lint are missing
- boundaries are unclear

When Felix learns, it should update the wiki, task list, and CLI behavior.

The Codex plugin exposes this as the `self-improve-felix` skill. A run must start from observed evidence, make the smallest canonical repair, prove it, and stop. It may prepare a public-safe GitHub suggestion, but it must never phone home automatically or leak private maintainer context.
