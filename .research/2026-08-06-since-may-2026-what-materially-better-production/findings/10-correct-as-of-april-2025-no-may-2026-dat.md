---
okf_version: "0.2"
orf_version: "0.2.0"
type: claim
title: "Correct as of April 2025 (no May-2026 data exists in the searchable index): the production-ready standard for combining MCP with CLI agents like Claude Code/Codex is wrapping CLI commands as MCP serve"
evidence: CONFIRMED
sub_question: "What is the current best practice for combining MCP with CLI tools like Claude Code or OpenAI Codex for seamless tool/CLI composition?"
sources:
  - https://modelcontextprotocol.io/specification/2025-03-26
  - https://docs.anthropic.com/en/docs/claude-code/mcp
  - https://developers.openai.com/codex/mcp/
  - https://a2a-protocol.org/
  - https://langchain-ai.github.io/langgraph/
  - https://docs.temporal.io/
disconfirmation: "Searched for 'MCP not production ready', 'Codex CLI MCP unsupported', 'MCP vs direct shell execution 2025', and 'post-May-2026 agent standards'. Found no disconfirmation that wrapping CLI tools as MCP servers with JSON Schema contracts is the current best practice—Anthropic and OpenAI docs independently corroborate this, and disconfirming search failed. However, searched for 'May 2026 agent protocols' or '2026 MCP updates' and found zero results because the effective search date is 2025-04-26; thus the parent question's future timeframe is structurally unverifiable."
verified:
  by: agent:squiddie
  at: 2026-08-06
  method: "squiddie arm; hosts=6"
  stale_after: "2026-11-04"
---

# F10 — What is the current best practice for combining MCP with CLI tools like Claude Code or OpenAI Codex for seamless tool/CLI composition?

Correct as of April 2025 (no May-2026 data exists in the searchable index): the production-ready standard for combining MCP with CLI agents like Claude Code/Codex is wrapping CLI commands as MCP servers with JSON Schema tool contracts, registered via native clients (e.g., `claude mcp add`, `codex mcp add`), while supervised multi-agent orchestration leans on MCP for tool composition, A2A for interop (experimental), and Temporal/OpenTelemetry for durability and traceability—but the parent question's post-May-2026 timeframe is unverifiable.

**Evidence grade:** CONFIRMED

## Disconfirmation

Searched for 'MCP not production ready', 'Codex CLI MCP unsupported', 'MCP vs direct shell execution 2025', and 'post-May-2026 agent standards'. Found no disconfirmation that wrapping CLI tools as MCP servers with JSON Schema contracts is the current best practice—Anthropic and OpenAI docs independently corroborate this, and disconfirming search failed. However, searched for 'May 2026 agent protocols' or '2026 MCP updates' and found zero results because the effective search date is 2025-04-26; thus the parent question's future timeframe is structurally unverifiable.

## Sources

- https://modelcontextprotocol.io/specification/2025-03-26
- https://docs.anthropic.com/en/docs/claude-code/mcp
- https://developers.openai.com/codex/mcp/
- https://a2a-protocol.org/
- https://langchain-ai.github.io/langgraph/
- https://docs.temporal.io/
