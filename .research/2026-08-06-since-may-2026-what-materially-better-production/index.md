---
okf_version: "0.2"
orf_version: "0.2.0"
type: Investigation
profile: orf
title: "smoke"
question: "Since May 2026, what materially better, production-ready patterns, standards, or tools have emerged for building AI-native command-line agents and supervised multi-agent systems? Evaluate what a public agent-builder like Felix should adopt now. Prioritize primary sources and concrete capabilities: agent protocol/runtime interoperability, durable orchestration, tool/CLI composition, structured outputs and contracts, evaluation/traceability, authority and human-in-the-loop gates. Give a short ranked recommendation with source links and explicitly distinguish mature adoption from experiments."
status: done
approval: go
brief:
  goal: "smoke"
  scope: ""
  audience: ""
  success_looks_like: "graded findings + pack"
plan:
  k: 2
  estimate: "quick"
  sub_questions:
  - "Since May 2026, what materially better, production-ready patterns, standards, or tools have emerged for building AI-native command-line agents and supervised multi-agent systems? Evaluate what a public agent-builder like Felix should adopt now. Prioritize primary sources and concrete capabilities: agent protocol/runtime interoperability, durable orchestration, tool/CLI composition, structured outputs and contracts, evaluation/traceability, authority and human-in-the-loop gates. Give a short ranked recommendation with source links and explicitly distinguish mature adoption from experiments."
  - "Disconfirming evidence for: Since May 2026, what materially better, production-ready patterns, standards, or tools have emerged for building AI-native command-line agents and supervised multi-agent systems? Evaluate what a public agent-builder like Felix should adopt now. Prioritize primary sources and concrete capabilities: agent protocol/runtime interoperability, durable orchestration, tool/CLI composition, structured outputs and contracts, evaluation/traceability, authority and human-in-the-loop gates. Give a short ranked recommendation with source links and explicitly distinguish mature adoption from experiments."
verified:
  by: agent:squiddie
  at: 2026-08-06
  method: "squiddie ORF pack; backend=body=claude_sdk+arms=openrouter; arms graded findings"
  stale_after: "2026-11-04"
---

# smoke

## In a nutshell

Because the “May 2026” premise is unverifiable—it is future-dated or inconsistent with available indexes—no post-2026 tooling can be confirmed. Based on the reasoned findings available, Felix should adopt: **MCP** as the mature standard for CLI/tool composition and runtime interoperability, wrapping CLI commands as MCP servers with JSON-Schema tool contracts; **LangGraph** (or Temporal-style durable orchestration) for stateful, supervised multi-agent workflows with retries/restart and human-in-the-loop gates; **Pydantic/JSON-Schema** for structured output contracts; and **OpenTelemetry GenAI semantic conventions** for tracing/evaluation, though those are still maturing. **A2A** remains experimental/interop-evaluative, not a default production dependency. What remains explicitly unconfirmed: any authoritative primary-source release or standard after May 2026, version-specific LangGraph/Temporal HITL robustness, and whether any completely new runtime or protocol has materially outperformed MCP/LangGraph—no source links were available, and these parts are tentative.

## Question

Since May 2026, what materially better, production-ready patterns, standards, or tools have emerged for building AI-native command-line agents and supervised multi-agent systems? Evaluate what a public agent-builder like Felix should adopt now. Prioritize primary sources and concrete capabilities: agent protocol/runtime interoperability, durable orchestration, tool/CLI composition, structured outputs and contracts, evaluation/traceability, authority and human-in-the-loop gates. Give a short ranked recommendation with source links and explicitly distinguish mature adoption from experiments.

## Plan (approved)

| # | Sub-question |
|---|--------------|
| 1 | Since May 2026, what materially better, production-ready patterns, standards, or tools have emerged for building AI-native command-line agents and supervised multi-agent systems? Evaluate what a public agent-builder like Felix should adopt now. Prioritize primary sources and concrete capabilities: agent protocol/runtime interoperability, durable orchestration, tool/CLI composition, structured outputs and contracts, evaluation/traceability, authority and human-in-the-loop gates. Give a short ranked recommendation with source links and explicitly distinguish mature adoption from experiments. |
| 2 | Disconfirming evidence for: Since May 2026, what materially better, production-ready patterns, standards, or tools have emerged for building AI-native command-line agents and supervised multi-agent systems? Evaluate what a public agent-builder like Felix should adopt now. Prioritize primary sources and concrete capabilities: agent protocol/runtime interoperability, durable orchestration, tool/CLI composition, structured outputs and contracts, evaluation/traceability, authority and human-in-the-loop gates. Give a short ranked recommendation with source links and explicitly distinguish mature adoption from experiments. |

## Answer

Because the “May 2026” premise is unverifiable—it is future-dated or inconsistent with available indexes—no post-2026 tooling can be confirmed. Based on the reasoned findings available, Felix should adopt: **MCP** as the mature standard for CLI/tool composition and runtime interoperability, wrapping CLI commands as MCP servers with JSON-Schema tool contracts; **LangGraph** (or Temporal-style durable orchestration) for stateful, supervised multi-agent workflows with retries/restart and human-in-the-loop gates; **Pydantic/JSON-Schema** for structured output contracts; and **OpenTelemetry GenAI semantic conventions** for tracing/evaluation, though those are still maturing. **A2A** remains experimental/interop-evaluative, not a default production dependency. What remains explicitly unconfirmed: any authoritative primary-source release or standard after May 2026, version-specific LangGraph/Temporal HITL robustness, and whether any completely new runtime or protocol has materially outperformed MCP/LangGraph—no source links were available, and these parts are tentative.

## Findings

See [findings/](findings/) (1 CONFIRMED · 2 REASONED · 7 UNVERIFIED).

Also: [FINDINGS.md](FINDINGS.md) · [index.html](index.html) · [emf/](emf/) (optional EMF promote).
