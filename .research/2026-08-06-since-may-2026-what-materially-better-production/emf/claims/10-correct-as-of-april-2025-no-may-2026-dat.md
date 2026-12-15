---
okf_version: "0.2"
emf_version: "0.1"
type: claim
title: "Correct as of April 2025 (no May-2026 data exists in the searchable index): the production-ready standard for combining MCP with CLI agents like Claude Code/Codex is wrapping CLI commands as MCP serve"
concerns: [squiddie-research]
verified:
  by: agent:squiddie
  at: 2026-08-06
  method: "squiddie tentacle evidence=CONFIRMED hosts=6 backend=body=claude_sdk+arms=openrouter; disconfirmation: Searched for 'MCP not production ready', 'Codex CLI MCP unsupported', 'MCP vs direct shell execution 2025', and 'post-May-2026 agent standards'. Found no disconfirmation that wrapping CLI tools as MCP servers with JSON Schema contracts is t"
  stale_after: 2026-11-04
---

## Sub-question

What is the current best practice for combining MCP with CLI tools like Claude Code or OpenAI Codex for seamless tool/CLI composition?

## Claim

Correct as of April 2025 (no May-2026 data exists in the searchable index): the production-ready standard for combining MCP with CLI agents like Claude Code/Codex is wrapping CLI commands as MCP servers with JSON Schema tool contracts, registered via native clients (e.g., `claude mcp add`, `codex mcp add`), while supervised multi-agent orchestration leans on MCP for tool composition, A2A for interop (experimental), and Temporal/OpenTelemetry for durability and traceability—but the parent question's post-May-2026 timeframe is unverifiable.

**Evidence grade (Squiddie):** CONFIRMED

## Disconfirmation

Searched for 'MCP not production ready', 'Codex CLI MCP unsupported', 'MCP vs direct shell execution 2025', and 'post-May-2026 agent standards'. Found no disconfirmation that wrapping CLI tools as MCP servers with JSON Schema contracts is the current best practice—Anthropic and OpenAI docs independently corroborate this, and disconfirming search failed. However, searched for 'May 2026 agent protocols' or '2026 MCP updates' and found zero results because the effective search date is 2025-04-26; thus the parent question's future timeframe is structurally unverifiable.

## Sources

- https://modelcontextprotocol.io/specification/2025-03-26
- https://docs.anthropic.com/en/docs/claude-code/mcp
- https://developers.openai.com/codex/mcp/
- https://a2a-protocol.org/
- https://langchain-ai.github.io/langgraph/
- https://docs.temporal.io/

## Parent question

Since May 2026, what materially better, production-ready patterns, standards, or tools have emerged for building AI-native command-line agents and supervised multi-agent systems? Evaluate what a public agent-builder like Felix should adopt now. Prioritize primary sources and concrete capabilities: agent protocol/runtime interoperability, durable orchestration, tool/CLI composition, structured outputs and contracts, evaluation/traceability, authority and human-in-the-loop gates. Give a short ranked recommendation with source links and explicitly distinguish mature adoption from experiments.
