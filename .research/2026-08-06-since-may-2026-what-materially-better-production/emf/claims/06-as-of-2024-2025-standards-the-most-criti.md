---
okf_version: "0.2"
emf_version: "0.1"
type: claim
title: "As of 2024-2025 standards, the most critical unmet capability for a public agent-builder like Felix is standardized, runtime-agnostic durable orchestration with explicit human-in-the-loop (HITL) gates"
concerns: [squiddie-research]
verified:
  by: agent:squiddie
  at: 2026-08-06
  method: "squiddie tentacle evidence=REASONED hosts=5 backend=body=claude_sdk+arms=openrouter; disconfirmation: Searched for 'MCP human-in-the-loop' and 'agent orchestration standard 2024' to disprove the gap. Found that MCP's sampling and roots features enable limited tool invocation but do not define explicit approval/deny gates or stateful retry s"
  stale_after: 2026-11-04
---

## Sub-question

What specific unmet capability (e.g., human-in-the-loop gates, runtime portability) should be prioritized for a public agent-builder like Felix, given current 2024 standards?

## Claim

As of 2024-2025 standards, the most critical unmet capability for a public agent-builder like Felix is standardized, runtime-agnostic durable orchestration with explicit human-in-the-loop (HITL) gates and audit trails, because MCP and A2A solve tool and agent interoperability but leave state management, retries, and approval workflows as ad-hoc implementation details.

**Evidence grade (Squiddie):** REASONED

## Disconfirmation

Searched for 'MCP human-in-the-loop' and 'agent orchestration standard 2024' to disprove the gap. Found that MCP's sampling and roots features enable limited tool invocation but do not define explicit approval/deny gates or stateful retry semantics. A2A focuses on agent-to-agent communication, not user authorization or durable transaction boundaries. Temporal offers durable execution but is generic (not agent-specific) and lacks native HITL primitives. No source showed a unified, production-ready standard covering both orchestration and HITL, so the gap remains.

## Sources

- https://modelcontextprotocol.io
- https://a2a-protocol.org
- https://docs.langchain.com/langgraph
- https://temporal.io/docs/durable-execution
- https://opentelemetry.io/docs/specs/semconv/gen-ai/

## Parent question

Since May 2026, what materially better, production-ready patterns, standards, or tools have emerged for building AI-native command-line agents and supervised multi-agent systems? Evaluate what a public agent-builder like Felix should adopt now. Prioritize primary sources and concrete capabilities: agent protocol/runtime interoperability, durable orchestration, tool/CLI composition, structured outputs and contracts, evaluation/traceability, authority and human-in-the-loop gates. Give a short ranked recommendation with source links and explicitly distinguish mature adoption from experiments.
