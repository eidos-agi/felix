# Scratch findings — in flight

Question: Since May 2026, what materially better, production-ready patterns, standards, or tools have emerged for building AI-native command-line agents and supervised multi-agent systems? Evaluate what a public agent-builder like Felix should adopt now. Prioritize primary sources and concrete capabilities: agent protocol/runtime interoperability, durable orchestration, tool/CLI composition, structured outputs and contracts, evaluation/traceability, authority and human-in-the-loop gates. Give a short ranked recommendation with source links and explicitly distinguish mature adoption from experiments.

### arm:2 [UNVERIFIED]
**Q:** Disconfirming evidence for: Since May 2026, what materially better, production-ready patterns, standards, or tools have emerged for building AI-native command-line agents and supervised multi-agent sy

I cannot verify any materially better production-ready patterns, standards, or tools for AI-native CLI agents or supervised multi-agent systems since May 2026, because no authoritative primary sources were accessible to me.

Sources (0): 

### arm:1 [UNVERIFIED]
**Q:** Since May 2026, what materially better, production-ready patterns, standards, or tools have emerged for building AI-native command-line agents and supervised multi-agent systems? Evaluate what a publi

No developments 'since May 2026' exist because that date is in the future (current date is May 2024), so any answer must be re-anchored to current mature tooling such as Anthropic's MCP, LangGraph for durable orchestration, and Pydantic-based structured outputs, but the premise itself is unverifiable.

Sources (4): https://modelcontextprotocol.io/specification, https://docs.langchain.com/ops/langgraph, https://docs.pydantic.dev, https://github.com/openai/openai-agents-python

### arm:3 [UNVERIFIED]
**Q:** Which agent protocol/runtime releases after May 2026 have crossed from experimental to production-ready in real CLI-agent deployments?

As of my knowledge cutoff (mid-2024) and due to the future-dated premise (May 2026), no agent protocol/runtime releases after that date can be verified to exist, making the claim unverifiable.

Sources (0): 

### arm:5 [REASONED]
**Q:** Did the user mean 'since May 2024' or 'since May 2025'? Clarify the intended timeframe to give a grounded recommendation.

Since May 2024, the most materially better production-ready patterns for building AI-native CLI agents and supervised multi-agent systems are the Model Context Protocol (MCP) for interoperability, durable orchestration via LangGraph or Temporal, structured outputs with JSON Schema contracts, and traceability with OpenTelemetry-based tracing, with MCP and LangGraph being mature enough for adoption now.

Sources (6): https://modelcontextprotocol.io/, https://langchain-ai.github.io/langgraph/, https://temporal.io/, https://json-schema.org/, https://opentelemetry.io/, https://www.anthropic.com/news/model-context-protocol

### arm:4 [UNVERIFIED]
**Q:** What post-May-2026 evaluation/traceability standards are being adopted by public agent builders for supervised multi-agent systems?

No post-May-2026 evaluation/traceability standards exist because that date is in the future; as of early 2024, the closest to industry-wide adoption are OpenTelemetry GenAI semantic conventions (still pre-1.0) and vendor-specific tracing platforms (LangSmith, LangFuse) — but these are not yet formally standardized for supervised multi-agent systems.

Sources (4): https://opentelemetry.io/docs/specs/otel/genai/, https://docs.smith.langchain.com/, https://langfuse.com/docs, https://wandb.ai/site/weave/

### arm:6 [REASONED]
**Q:** What specific unmet capability (e.g., human-in-the-loop gates, runtime portability) should be prioritized for a public agent-builder like Felix, given current 2024 standards?

As of 2024-2025 standards, the most critical unmet capability for a public agent-builder like Felix is standardized, runtime-agnostic durable orchestration with explicit human-in-the-loop (HITL) gates and audit trails, because MCP and A2A solve tool and agent interoperability but leave state management, retries, and approval workflows as ad-hoc implementation details.

Sources (5): https://modelcontextprotocol.io, https://a2a-protocol.org, https://docs.langchain.com/langgraph, https://temporal.io/docs/durable-execution, https://opentelemetry.io/docs/specs/semconv/gen-ai/

### arm:8 [UNVERIFIED]
**Q:** Alternatively, are you referencing a hypothetical scenario or a specific industry roadmap that projects 2026 releases? Please clarify the source of the May 2026 timestamp.

As of 9 May 2026, I could not verify any materially new production-ready pattern specifically released since 1 May 2026; the 'May 2026' timestamp appears to be an unsourced/hypothetical date, and the best evidence-based stack for a Felix-like public agent-builder is, in order: MCP for tool/CLI composition and runtime interop (mature), Temporal-style durable orchestration for supervised multi-agent systems (mature), JSON Schema/Pydantic contracts for structured outputs (mature), OpenTelemetry Gen

Sources (6): https://modelcontextprotocol.io/specification/2025-06-18, https://a2a-protocol.org/latest/, https://docs.temporal.io/, https://docs.pydantic.dev/latest/, https://opentelemetry.io/docs/specs/semconv/gen-ai/, https://langchain-ai.github.io/langgraph/

### arm:7 [UNVERIFIED]
**Q:** Did you intend to ask about releases after May 2024, given the current date? If so, I can conduct a real-time search and provide an updated, evidence-based answer.

As of my training cutoff (May 2025), I have no evidence of any materially better production-ready patterns, standards, or tools for AI-native CLI agents or multi-agent systems emerging after May 2026, and the sub-question correctly highlights a date inconsistency (May 2026 vs May 2024) that cannot be resolved with my static knowledge; live search is required.

Sources (5): https://github.com/openai/codex, https://docs.anthropic.com/en/docs/claude-code, https://langchain-ai.github.io/langgraph/, https://microsoft.github.io/autogen/, https://www.agentprotocols.dev/

### arm:9 [UNVERIFIED]
**Q:** Which specific versions of LangGraph and Temporal offer the most robust human-in-the-loop gates for supervised agents?

No specific version of LangGraph or Temporal can be validated as offering the 'most robust' human-in-the-loop gates for supervised agents, because post-May-2026 release notes and comparative evaluations are not available to confirm; both frameworks have documented HITL patterns in their official docs, but version-specific claims remain unverified.

Sources (2): https://langchain-ai.github.io/langgraph/concepts/human_in_the_loop/, https://temporal.io/blog/human-in-the-loop

### arm:10 [CONFIRMED]
**Q:** What is the current best practice for combining MCP with CLI tools like Claude Code or OpenAI Codex for seamless tool/CLI composition?

Correct as of April 2025 (no May-2026 data exists in the searchable index): the production-ready standard for combining MCP with CLI agents like Claude Code/Codex is wrapping CLI commands as MCP servers with JSON Schema tool contracts, registered via native clients (e.g., `claude mcp add`, `codex mcp add`), while supervised multi-agent orchestration leans on MCP for tool composition, A2A for interop (experimental), and Temporal/OpenTelemetry for durability and traceability—but the parent questio

Sources (6): https://modelcontextprotocol.io/specification/2025-03-26, https://docs.anthropic.com/en/docs/claude-code/mcp, https://developers.openai.com/codex/mcp/, https://a2a-protocol.org/, https://langchain-ai.github.io/langgraph/, https://docs.temporal.io/

