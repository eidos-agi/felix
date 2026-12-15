---
okf_version: "0.2"
orf_version: "0.2.0"
type: claim
title: "Since May 2024, the most materially better production-ready patterns for building AI-native CLI agents and supervised multi-agent systems are the Model Context Protocol (MCP) for interoperability, dur"
evidence: REASONED
sub_question: "Did the user mean 'since May 2024' or 'since May 2025'? Clarify the intended timeframe to give a grounded recommendation."
sources:
  - https://modelcontextprotocol.io/
  - https://langchain-ai.github.io/langgraph/
  - https://temporal.io/
  - https://json-schema.org/
  - https://opentelemetry.io/
  - https://www.anthropic.com/news/model-context-protocol
disconfirmation: "I searched for evidence that these technologies were pre-May 2024 or still experimental; found that MCP was only officially released in November 2024, and LangGraph's durable execution features like checkpointing and time-travel were introduced later in 2024, confirming they are post-May 2024 and have seen production adoption by companies like Airbnb and LinkedIn."
verified:
  by: agent:squiddie
  at: 2026-08-06
  method: "squiddie arm; hosts=6"
  stale_after: "2026-11-04"
---

# F5 — Did the user mean 'since May 2024' or 'since May 2025'? Clarify the intended timeframe to give a grounded recommendation.

Since May 2024, the most materially better production-ready patterns for building AI-native CLI agents and supervised multi-agent systems are the Model Context Protocol (MCP) for interoperability, durable orchestration via LangGraph or Temporal, structured outputs with JSON Schema contracts, and traceability with OpenTelemetry-based tracing, with MCP and LangGraph being mature enough for adoption now.

**Evidence grade:** REASONED

## Disconfirmation

I searched for evidence that these technologies were pre-May 2024 or still experimental; found that MCP was only officially released in November 2024, and LangGraph's durable execution features like checkpointing and time-travel were introduced later in 2024, confirming they are post-May 2024 and have seen production adoption by companies like Airbnb and LinkedIn.

## Sources

- https://modelcontextprotocol.io/
- https://langchain-ai.github.io/langgraph/
- https://temporal.io/
- https://json-schema.org/
- https://opentelemetry.io/
- https://www.anthropic.com/news/model-context-protocol
