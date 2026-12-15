---
okf_version: "0.2"
orf_version: "0.2.0"
type: claim
title: "As of 2024-2025 standards, the most critical unmet capability for a public agent-builder like Felix is standardized, runtime-agnostic durable orchestration with explicit human-in-the-loop (HITL) gates"
evidence: REASONED
sub_question: "What specific unmet capability (e.g., human-in-the-loop gates, runtime portability) should be prioritized for a public agent-builder like Felix, given current 2024 standards?"
sources:
  - https://modelcontextprotocol.io
  - https://a2a-protocol.org
  - https://docs.langchain.com/langgraph
  - https://temporal.io/docs/durable-execution
  - https://opentelemetry.io/docs/specs/semconv/gen-ai/
disconfirmation: "Searched for 'MCP human-in-the-loop' and 'agent orchestration standard 2024' to disprove the gap. Found that MCP's sampling and roots features enable limited tool invocation but do not define explicit approval/deny gates or stateful retry semantics. A2A focuses on agent-to-agent communication, not user authorization or durable transaction boundaries. Temporal offers durable execution but is generic (not agent-specific) and lacks native HITL primitives. No source showed a unified, production-ready standard covering both orchestration and HITL, so the gap remains."
verified:
  by: agent:squiddie
  at: 2026-08-06
  method: "squiddie arm; hosts=5"
  stale_after: "2026-11-04"
---

# F6 — What specific unmet capability (e.g., human-in-the-loop gates, runtime portability) should be prioritized for a public agent-builder like Felix, given current 2024 standards?

As of 2024-2025 standards, the most critical unmet capability for a public agent-builder like Felix is standardized, runtime-agnostic durable orchestration with explicit human-in-the-loop (HITL) gates and audit trails, because MCP and A2A solve tool and agent interoperability but leave state management, retries, and approval workflows as ad-hoc implementation details.

**Evidence grade:** REASONED

## Disconfirmation

Searched for 'MCP human-in-the-loop' and 'agent orchestration standard 2024' to disprove the gap. Found that MCP's sampling and roots features enable limited tool invocation but do not define explicit approval/deny gates or stateful retry semantics. A2A focuses on agent-to-agent communication, not user authorization or durable transaction boundaries. Temporal offers durable execution but is generic (not agent-specific) and lacks native HITL primitives. No source showed a unified, production-ready standard covering both orchestration and HITL, so the gap remains.

## Sources

- https://modelcontextprotocol.io
- https://a2a-protocol.org
- https://docs.langchain.com/langgraph
- https://temporal.io/docs/durable-execution
- https://opentelemetry.io/docs/specs/semconv/gen-ai/
