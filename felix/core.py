from __future__ import annotations

from dataclasses import dataclass
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time
import urllib.error
import urllib.request


REPO_ROOT = Path(__file__).resolve().parents[1]
WIKI_ROOT = REPO_ROOT / "wiki" / "felix"
AGENT_TEMPLATE_ROOT = REPO_ROOT / "templates" / "python-agent-cli"
AGENT_WAKEUP_TEMPLATE = REPO_ROOT / "templates" / "AGENTS.md"
AGENTIC_INTELLIGENCE_CONTEXT_URL = (
    "https://gist.githubusercontent.com/dshanklin-bv/"
    "0ea9eae3845566a255f4fe9e0bf21590/raw/agentic_intelligence.md"
)
AGENTIC_INTELLIGENCE_CONTEXT_MODE = "rolling"


@dataclass(frozen=True)
class AgentSpec:
    name: str
    role: str
    repo: str
    status: str
    next_action: str


@dataclass(frozen=True)
class SelfCheck:
    name: str
    ok: bool
    detail: str


@dataclass(frozen=True)
class ScaffoldFile:
    path: Path
    content: str


@dataclass(frozen=True)
class ScaffoldResult:
    root: Path
    files: tuple[ScaffoldFile, ...]
    wrote: bool
    skipped: tuple[Path, ...] = ()


@dataclass(frozen=True)
class BrandSafetyFinding:
    path: Path
    reference: str


@dataclass(frozen=True)
class PluginDistributionPlan:
    source: Path
    name: str
    description: str
    kind_type: str
    signals: tuple[str, ...]
    required_distribution_files: tuple[str, ...]
    marketplace_entry: dict
    website_path: str
    install_command: str
    blockers: tuple[str, ...]
    warnings: tuple[str, ...]
    quality_gates: tuple[str, ...]


@dataclass(frozen=True)
class PluginDoctorCheck:
    name: str
    ok: bool
    detail: str


@dataclass(frozen=True)
class PluginDoctorReport:
    source: Path
    name: str
    ok: bool
    checks: tuple[PluginDoctorCheck, ...]
    tools: tuple[str, ...]
    skill_tool_references: tuple[str, ...]
    blockers: tuple[str, ...]
    warnings: tuple[str, ...]


@dataclass(frozen=True)
class CleanupPluginCopy:
    name: str
    path: Path
    surface: str
    slug: str
    alias: str
    description: str


@dataclass(frozen=True)
class CleanupItem:
    id: str
    priority: str
    kind: str
    slug: str
    problem: str
    impact: str
    proposed_action: str
    validation: tuple[str, ...]
    rollback: str
    paths: tuple[Path, ...]
    apply_command: tuple[str, ...] = ()
    canonical_path: Path | None = None
    derived_paths: tuple[Path, ...] = ()
    copy_status: tuple[str, ...] = ()
    suggested_commands: tuple[str, ...] = ()


@dataclass(frozen=True)
class CleanupScan:
    copies: tuple[CleanupPluginCopy, ...]
    items: tuple[CleanupItem, ...]


AGENTIC_INSTRUCTIONS: dict[str, tuple[str, ...]] = {
    "plugin_plan": (
        "define the agentic capability before choosing plugin shape",
        "identify the canonical source before editing marketplace, cache, or installed copies",
        "keep Codex/Claude plugins and MCP shims thin unless they own distinct behavior",
        "validate the source and derived distribution surfaces before claiming readiness",
    ),
    "plugin_doctor": (
        "doctor PASS/FAIL is evidence to reconcile, not a verdict to parrot",
        "fix blockers in the canonical source before repairing generated installs or caches",
        "do not claim plugin health until manifest, runtime, and agent-discovery checks agree",
    ),
    "cleanup_scan": (
        "scan is inventory only; do not delete or sync from scan output",
        "use the scan to identify possible source, cache, marketplace, and installed surfaces",
        "move to cleanup plan before proposing mutations",
    ),
    "cleanup_plan": (
        "repair the canonical source before syncing derived copies outward",
        "stop if source ownership is ambiguous or private/public boundaries are unclear",
        "sync or reinstall derived copies only after validation is clean",
        "apply only guarded safe cleanup items returned by this plan",
    ),
}


BRAND_SAFETY_FORBIDDEN_REFERENCES = (
    "fix" + "-it",
    "fix" + " it",
    "fix" + "it",
    "wreck" + "-it",
    "wreck" + " it",
    "ral" + "ph",
    "dis" + "ney",
    "felix " + "jr",
)
BRAND_SAFETY_IGNORED_PARTS = frozenset(
    {".git", ".pytest_cache", ".ruff_cache", ".venv", "felix.egg-info", "__pycache__"}
)
BRAND_SAFETY_TEXT_SUFFIXES = frozenset({"", ".md", ".py", ".toml", ".txt"})
OVERLAP_STOPWORDS = frozenset(
    {
        "agent",
        "agents",
        "and",
        "for",
        "the",
        "with",
        "work",
        "works",
        "working",
        "system",
        "systems",
        "maintain",
        "maintainer",
        "maintenance",
        "cli",
        "build",
        "docs",
        "repo",
        "repos",
        "task",
        "tasks",
        "wiki",
    }
)

DEFAULT_CLEANUP_ROOTS = (
    Path.home() / "plugins",
    Path.home() / ".codex" / "plugins" / "cache" / "eidos-agi",
    Path.home() / ".eidos" / "plugins",
    Path.home() / "repos-eidos-agi" / "eidos-marketplace" / "plugins",
    *tuple(sorted(Path.home().glob("repos-*"))),
)


AGENTS: tuple[AgentSpec, ...] = (
    AgentSpec(
        "reeves",
        "operating-system and routing front door",
        "external/reference",
        "existing",
        "Route specialist requests to dedicated agents instead of absorbing every domain.",
    ),
    AgentSpec(
        "leinad",
        "adversarial judgment companion",
        "external/reference",
        "existing",
        "Keep profile, principles, and transcript-derived improvements fresh.",
    ),
    AgentSpec(
        "scry",
        "scheduled transcript judgment miner",
        "external/reference",
        "existing",
        "Add schedule/resource gates before unattended runs.",
    ),
    AgentSpec(
        "surfari",
        "learning web-surfing consultant",
        "external/reference",
        "existing",
        "Implement safe agent-browser session execution after the study task closes.",
    ),
    AgentSpec(
        "knox",
        "secrets and access agent",
        "registered",
        "registered",
        "Ship private repo with Touch ID unlock, no raw secrets in Git/wiki/logs.",
    ),
    AgentSpec(
        "capcom",
        "mission-control communicator for important outreach",
        "registered",
        "registered",
        "Ship private repo with notification policy, channel routing, acknowledgement tracking.",
    ),
    AgentSpec(
        "dewey",
        "AI librarian for local indexed context retrieval",
        "registered",
        "registered",
        "Ship private repo that indexes local code/docs/context so agents retrieve precise context instead of rereading huge files.",
    ),
    AgentSpec(
        "felix",
        "agent-builder and maintainer",
        "https://github.com/eidos-agi/felix",
        "active",
        "Own standards, roadmap, scaffolds, health checks, and repair playbooks.",
    ),
)


SUBCONSCIOUS_GATING_CRITERIA = (
    "agent does judgment work — applies rules, principles, encoded preferences",
    "agent has a corrections stream — humans actively correct or refine its output over time",
    "agent has stable long-term preferences to align with — visionlog, north stars, stakeholder model, or documented principles",
    "agent runs across days/weeks of usage so accumulated experience can compound",
    "agent is NOT a primitive whose value is determinism (secrets, retrieval, identity, communication)",
)


SUBCONSCIOUS_PRIMITIVE_INGREDIENTS = (
    "observation store: append-only jsonl of (assistant_claim, user_correction, scenario_signature, classification, local_categories) records",
    "fixed scenario-shape vocabulary: ~10 stable kebab-case tags so observations cluster reliably across runs",
    "selection function: per-(scenario_shape, rule) utility scores derived from observations with time-decay",
    "terse priority hint: a single-line emphasis cue in the agent's reasoning prompt — never duplicated rule bodies",
    "proposal queue: human-gated path for promoting recurring patterns to hand-authored rules",
    "broad miner: optional capture of any user-turn after a substantive claim, not only correction-shaped pushback",
    "off-path operation: classification + indexing run as batch admin commands, not on the request path",
    "camouflage discipline: outputs draw entirely from canonical rules + memory; subconscious shapes selection, never invents content",
)


SUBCONSCIOUS_FIT: dict[str, tuple[str, str]] = {
    # name -> (recommendation, reasoning)
    "reeves": (
        "fit",
        "chief-of-staff routing decisions are judgment work; corrections come from Daniel; long-term plan is the cockpit fleet",
    ),
    "leinad": (
        "fit",
        "first instance of the pattern; adversarial judgment is the canonical use case",
    ),
    "scry": (
        "fit",
        "judgment miner by name; outputs are exactly what the subconscious learns from",
    ),
    "kai": (
        "fit",
        "founder multitool — recommendations across domains have revealable preferences",
    ),
    "surfari": (
        "evaluate",
        "depends on whether output is recommendation (fits) or pure retrieval (skip); interview to decide",
    ),
    "felix": (
        "evaluate",
        "agent-builder could learn Daniel's scaffolding preferences eventually, but premature until felix has more usage",
    ),
    "kids": (
        "evaluate",
        "family operations have a different pressure shape than agent corrections; interview to decide",
    ),
    "knox": (
        "skip",
        "secrets and access must be deterministic; learned drift would be a security regression",
    ),
    "capcom": (
        "skip",
        "communicator is operations-shaped; no judgment to bias and no corrections stream to learn from",
    ),
    "dewey": (
        "skip",
        "retrieval should be deterministic; biased retrieval is a quality bug, not a feature",
    ),
}


STANDARD_AGENT_REQUIREMENTS = (
    "agentic capability before software artifact: define judgment, memory, tools, coordination, goals, boundaries, and proof before repo/package/CLI shape",
    "canonical-source discipline: identify the source-owned repo/plugin before editing generated caches, installed copies, marketplace bundles, or local shims",
    "duplicate cleanup discipline: find duplicate plugins/software, choose one canonical owner, sync outward from it, then retire stale copies only after validation",
    "no duplicated-code doctrine: shared behavior belongs in a source-owned library/CLI/schema; plugins and MCP shims should stay thin pointers unless they own distinct behavior",
    "public or private repository visibility chosen explicitly",
    "setup-first discipline: agent setup is the highest-leverage decision in the stack",
    "runnable CLI with an explicit run mode: source checkout, editable install, packaged install, or project-local invocation",
    "explicit knowledge home: repo-native wiki/docs, central wiki section, or parent-project docs",
    "explicit task home: repo-native task list, central project/task system, or parent-project task list",
    "explicit live-state owner for catalogs, probes, learned facts, and operational status",
    "decision records for topology, repo, knowledge, tasks, live state, run mode, coupling, drift, reversibility, and proof",
    "north-stars page",
    "self-improvement loop page",
    "tests for core agentic behavior and local substrate behavior",
    "README with role, boundaries, commands, and safety gates",
    "AGENTS.md wakeup file that tells a fresh LLM what to read before thinking",
    "original agent identity image or image prompt that avoids copyright imitation and includes the visible agent name",
    "brand-safety scan for protected references in product, docs, prompts, and generated scaffolds",
    "open-source health files when the agent may become reusable public agentic software",
    "router or orchestrator entry",
    "abstract agent interface so Felix works on capabilities, not storage layout",
    "pre-scaffold interview covering role boundary, constraints, overlap, and proof",
    "Agentic Intelligence primitives: thinking, tools, memory, coordination, and goal orientation",
    "memory as thinking substrate, not an optional tool call",
    "tools as instruments for world access; tool outputs are evidence, not verdicts",
    "coordination as a meta-layer for aligning wants and don't-wants across agents and humans",
    "hierarchical design across thinking, tools, memory, and coordination layers",
    "North Star goal-orientation for self-improvement",
    "agentic intelligence context injection that fetches the latest configured gist before the LLM thinks",
    "agent command framing that asks for have, want, and don't want before action",
    "tool output reconciliation that treats tools as evidence, not verdicts",
)


def list_agents() -> tuple[AgentSpec, ...]:
    return AGENTS


def find_agent(name: str) -> AgentSpec:
    normalized = name.lower().strip()
    for agent in AGENTS:
        if agent.name == normalized:
            return agent
    raise KeyError(f"Unknown agent: {name}")


def standards() -> tuple[str, ...]:
    return STANDARD_AGENT_REQUIREMENTS


def _agentic_instruction_payload(key: str) -> list[str]:
    return list(AGENTIC_INSTRUCTIONS[key])


def _append_agentic_instruction(lines: list[str], key: str) -> None:
    lines.extend(["", "Agentic instruction:"])
    lines.extend(f"- {instruction}" for instruction in AGENTIC_INSTRUCTIONS[key])


@dataclass(frozen=True)
class SubconsciousAssessment:
    name: str
    recommendation: str  # fit | evaluate | skip
    reasoning: str


def subconscious_criteria() -> tuple[str, ...]:
    """Gating criteria for whether an agent should have a subconscious primitive."""
    return SUBCONSCIOUS_GATING_CRITERIA


def subconscious_primitive_ingredients() -> tuple[str, ...]:
    """The minimum ingredients an agent's subconscious should include."""
    return SUBCONSCIOUS_PRIMITIVE_INGREDIENTS


def assess_subconscious_fit(name: str) -> SubconsciousAssessment:
    """Recommend whether an agent should adopt the subconscious primitive."""
    normalized = name.lower().strip()
    rec, reason = SUBCONSCIOUS_FIT.get(
        normalized,
        (
            "evaluate",
            "agent not in known registry; run `felix interview` first and apply the gating criteria",
        ),
    )
    return SubconsciousAssessment(name=normalized, recommendation=rec, reasoning=reason)


def render_subconscious_criteria() -> str:
    lines = [
        "Subconscious gating criteria (an agent should adopt the primitive only if MOST of these hold)",
        "",
    ]
    for item in SUBCONSCIOUS_GATING_CRITERIA:
        lines.append(f"- {item}")
    lines.extend(
        [
            "",
            "Default: do NOT add the subconscious. It is an optional primitive, not a Felix standard.",
            "Promotion to a standard requires a second proven instance beyond leinad.",
        ]
    )
    return "\n".join(lines)


def render_subconscious_template() -> str:
    lines = [
        "Subconscious primitive — minimum ingredients for an agent that adopts it",
        "",
    ]
    for item in SUBCONSCIOUS_PRIMITIVE_INGREDIENTS:
        lines.append(f"- {item}")
    lines.extend(
        [
            "",
            "Reference implementation: leinad's wiki/leinad/raw/subconscious/ + leinad/subconscious.py + leinad/subconscious_index.py.",
            "Storage convention: <repo>/wiki/<agent>/raw/subconscious/{observations.jsonl,patterns.json,index.json,proposals/}.",
            "Mechanism: terse priority hint in the agent's reasoning prompt + reordering — never duplicated rule bodies.",
        ]
    )
    return "\n".join(lines)


def render_subconscious_assessment(name: str | None = None) -> str:
    if name:
        result = assess_subconscious_fit(name)
        marker = {"fit": "ADOPT", "evaluate": "INTERVIEW", "skip": "SKIP"}.get(
            result.recommendation, "?"
        )
        return "\n".join(
            [
                f"Subconscious assessment for {result.name}: {marker}",
                f"recommendation: {result.recommendation}",
                f"reasoning: {result.reasoning}",
            ]
        )
    lines = ["Subconscious fit across known agents", ""]
    for agent in AGENTS:
        result = assess_subconscious_fit(agent.name)
        marker = {"fit": "ADOPT", "evaluate": "INTERVIEW", "skip": "SKIP"}.get(
            result.recommendation, "?"
        )
        lines.append(f"- {agent.name:<10} {marker:<10} {result.reasoning}")
    return "\n".join(lines)


def agentic_context_source() -> str:
    return "\n".join(
        [
            f"mode: {AGENTIC_INTELLIGENCE_CONTEXT_MODE}",
            f"url: {AGENTIC_INTELLIGENCE_CONTEXT_URL}",
            "semantics: rolling latest; production agents may choose a pinned raw gist URL when stability matters",
        ]
    )


def fetch_agentic_context(timeout_seconds: float = 10.0, attempts: int = 2) -> str:
    last_error: Exception | None = None
    for attempt in range(1, max(1, attempts) + 1):
        try:
            with urllib.request.urlopen(
                AGENTIC_INTELLIGENCE_CONTEXT_URL, timeout=timeout_seconds
            ) as response:
                return response.read().decode("utf-8")
        except (urllib.error.URLError, TimeoutError) as exc:
            last_error = exc
            if attempt < attempts:
                time.sleep(0.25)
    raise RuntimeError(
        f"Could not fetch agentic intelligence context from {AGENTIC_INTELLIGENCE_CONTEXT_URL}: {last_error}"
    ) from last_error


def _brand_safety_files(root: Path) -> tuple[Path, ...]:
    return tuple(
        path
        for path in root.rglob("*")
        if path.is_file()
        and path.suffix in BRAND_SAFETY_TEXT_SUFFIXES
        and not any(part in BRAND_SAFETY_IGNORED_PARTS for part in path.parts)
    )


def audit_brand_safety(root: Path | None = None) -> tuple[BrandSafetyFinding, ...]:
    scan_root = (root or REPO_ROOT).resolve()
    findings: list[BrandSafetyFinding] = []
    for path in _brand_safety_files(scan_root):
        text = path.read_text(encoding="utf-8", errors="ignore").lower()
        for reference in BRAND_SAFETY_FORBIDDEN_REFERENCES:
            if reference in text:
                findings.append(BrandSafetyFinding(path, reference))
    return tuple(findings)


def render_brand_safety(root: Path | None = None) -> str:
    scan_root = (root or REPO_ROOT).resolve()
    findings = audit_brand_safety(scan_root)
    lines = [
        f"Felix brand-safety audit: {'PASS' if not findings else 'FAIL'}",
        f"root: {scan_root}",
        "",
    ]
    if not findings:
        lines.append("- no protected-reference terms found")
        return "\n".join(lines)
    for finding in findings:
        lines.append(f"- {finding.path}: {finding.reference}")
    return "\n".join(lines)


def likely_agent_overlaps(text: str) -> tuple[AgentSpec, ...]:
    lowered = text.lower()
    tokens = {
        token
        for token in re.findall(r"[a-z0-9]+", lowered)
        if len(token) >= 4 and token not in OVERLAP_STOPWORDS
    }
    overlaps: list[AgentSpec] = []
    for agent in AGENTS:
        haystack = f"{agent.name} {agent.role} {agent.next_action}".lower()
        if agent.name in tokens or any(token in haystack for token in tokens):
            overlaps.append(agent)
    return tuple(overlaps)


def render_agent_interview(name: str, purpose: str = "") -> str:
    agent_name = normalize_agent_name(name)
    title = _title_for(agent_name)
    overlaps = likely_agent_overlaps(f"{agent_name} {purpose}")
    lines = [
        f"Felix agent interview: {title}",
        "",
        "Do not scaffold yet unless these answers are clear.",
        "",
        "Setup principle",
        "Agent setup is the highest-leverage decision in the stack. Choose ontology, autonomy boundary, coupling, memory substrate, source-of-truth topology, run mode, and proof loop consciously before writing files.",
        "",
        "Role boundary",
        "1. What job would a competent human own here?",
        "2. What decisions should this agent make by itself?",
        "3. What decisions must stay with the user or another agent?",
        "4. Which existing agent might already own this work?",
        "5. What topology fits this agent: free agent, specialist, embedded project tool, org-chart role, router, auditor, librarian, communicator, or operator?",
        "6. If it has relationships, which agents are its upstream requesters, peers, downstream consumers, and escalation paths?",
        "",
        "Have / want / don't want",
        "7. Have: what systems, repos, data, credentials, docs, and constraints exist now?",
        "8. Want: what one-command maintenance loop should this agent make possible?",
        "9. Don't want: what private leakage, unsafe automation, overlap, or technically-correct-but-wrong behavior must be avoided?",
        "",
        "Methods and proof",
        "10. What should `doctor` check?",
        "11. What should `check` verify before shipping?",
        "12. What probes, catalogs, or local diagnostics replace slow deploy/manual guessing loops?",
        "13. Where do durable knowledge, task execution, live state, and learned facts belong: this repo, a central wiki, a parent project, or another agent?",
        "14. Should the CLI run from source checkout, editable install, packaged install, or project-local invocation?",
        "15. What brand-safety, secret-safety, finance/legal, or domain-specific gates apply?",
        "",
        "Scaffold decision",
        "16. Is this only a narrow embedded project tool, or a durable agent role that deserves its own repo?",
        "17. What CLI verbs should exist on day one?",
        "18. What files should be generated beyond the Felix defaults?",
        "19. What done proof shows this agent is not just a wrapper around another agent's responsibility?",
        "",
        "Decision record",
        "20. For each major choice, what options did the agent consider?",
        "21. Which option does the agent recommend, and why?",
        "22. What does the human choose or override?",
        "23. What coupling, drift, reversibility, migration, and ownership risks does this choice create?",
        "24. What proof would show the decision was good after real use?",
        "",
        "Known-agent overlap check",
    ]
    if overlaps:
        for agent in overlaps:
            lines.append(f"- possible overlap: {agent.name} — {agent.role}")
    else:
        lines.append("- no obvious registered-agent overlap from the name/purpose")
    lines.extend(
        [
            "",
            "Next action",
            f"- Answer the interview, then run `felix scaffold {agent_name}` for dry-run review.",
            "- Use `--write` only after role boundary, overlap, constraints, and proof are clear.",
        ]
    )
    return "\n".join(lines)


def agent_template_files() -> tuple[Path, ...]:
    return (
        AGENT_WAKEUP_TEMPLATE,
        AGENT_TEMPLATE_ROOT / "agentic_context.py",
        AGENT_TEMPLATE_ROOT / "cli.py",
    )


def render_agent_template() -> str:
    lines = [
        "Felix Python agent CLI template",
        f"template: {AGENT_TEMPLATE_ROOT.relative_to(REPO_ROOT)}",
        "",
        "Copy these files into the generated repo:",
    ]
    for path in agent_template_files():
        lines.append(f"- {path.relative_to(REPO_ROOT)}")
    lines.extend(
        [
            "",
            "The template provides:",
            "- agentic-context: fetches the latest live Agentic Intelligence gist",
            "- agentic-context-source: prints whether the gist context is rolling or pinned plus the raw URL",
            "- agent: frames a request as have / want / don't want, evidence, judgment, first action, and done proof",
            "- primitives stance: thinking, tools, memory, coordination, and goal orientation",
            "- memory stance: memory is substrate, not cognition and not an optional tool call",
            "- tool-output stance: evidence to reconcile, not verdicts to parrot",
            "- AGENTS.md: wakeup instructions for a fresh LLM entering the repo",
            "",
            "Optional add-ons (NOT in the default template):",
            "- subconscious primitive: per-scenario-shape rule emphasis, learned from observed corrections; only for judgment-shaped agents that meet the gating criteria. See `felix subconscious criteria`.",
        ]
    )
    return "\n".join(lines)


def normalize_agent_name(name: str) -> str:
    normalized = re.sub(r"[^a-z0-9-]+", "-", name.lower().strip()).strip("-")
    if not normalized:
        raise ValueError("agent name must contain at least one letter or number")
    return normalized


def package_name_for(agent_name: str) -> str:
    return normalize_agent_name(agent_name).replace("-", "_")


def normalize_plugin_name(name: str) -> str:
    normalized = re.sub(r"[^a-z0-9]+", "-", name.lower().strip()).strip("-")
    normalized = re.sub(r"-+", "-", normalized)
    if not normalized:
        raise ValueError("plugin name must contain at least one letter or number")
    return normalized[:64]


def _load_plugin_json(path: Path) -> dict | None:
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return {"_error": f"{path}: {exc}"}


def _plugin_file_presence(root: Path) -> dict[str, bool]:
    return {
        filename: (root / filename).exists()
        for filename in (
            "README.md",
            "LICENSE",
            "CHANGELOG.md",
            "CONTRIBUTING.md",
            "CODE_OF_CONDUCT.md",
            "SECURITY.md",
        )
    }


def _detect_plugin_kind(
    root: Path, *, has_codex_manifest: bool
) -> tuple[str, tuple[str, ...]]:
    has_skills = (root / "skills").exists()
    has_commands = (root / "commands").exists()
    has_mcp = (root / ".mcp.json").exists()
    if has_skills or has_commands:
        signals = ["ships_skills", "opinionated_workflow"]
        if has_commands:
            signals.append("progressive_reveal")
        return "forge", tuple(signals)
    signals = ["single_capability"]
    if has_mcp:
        signals.extend(["mcp_server", "uvx_shim"])
    if has_codex_manifest:
        signals.append("codex_plugin")
    return "tool", tuple(signals)


def plugin_distribution_plan(
    source: Path, *, target: str = "eidos-marketplace"
) -> PluginDistributionPlan:
    if target != "eidos-marketplace":
        raise ValueError(
            "Felix currently supports plugin distribution plans only for target: eidos-marketplace"
        )

    root = source.expanduser().resolve()
    codex_manifest = _load_plugin_json(root / ".codex-plugin" / "plugin.json")
    claude_manifest = _load_plugin_json(root / ".claude-plugin" / "plugin.json")
    mcp_manifest = _load_plugin_json(root / ".mcp.json")
    manifest = codex_manifest or claude_manifest or {}
    raw_name = str(manifest.get("name") or root.name)
    name = normalize_plugin_name(raw_name)
    description = str(
        manifest.get("description")
        or manifest.get("interface", {}).get("shortDescription")
        or f"{name} plugin"
    )
    kind_type, signals = _detect_plugin_kind(
        root, has_codex_manifest=bool(codex_manifest)
    )
    common_files = _plugin_file_presence(root)

    blockers: list[str] = []
    for maybe_manifest in (codex_manifest, claude_manifest, mcp_manifest):
        if maybe_manifest and maybe_manifest.get("_error"):
            blockers.append(maybe_manifest["_error"])
    if not common_files["README.md"]:
        blockers.append("missing README.md")
    if not common_files["LICENSE"]:
        blockers.append("missing LICENSE")

    warnings = tuple(
        f"missing {filename}"
        for filename, exists in common_files.items()
        if not exists and filename not in {"README.md", "LICENSE"}
    )
    marketplace_entry = {
        "name": name,
        "description": description,
        "source": f"./plugins/{name}",
        "category": "development" if kind_type == "forge" else "agent-tools",
        "homepage": f"https://github.com/eidos-agi/eidos-marketplace/tree/main/plugins/{name}",
        "license": "MIT" if common_files["LICENSE"] else "TBD",
        "tags": ["plugin", "eidos", kind_type],
        "x-eidos": {
            "kind": {
                "type": kind_type,
                "signals": list(signals),
            },
            "audit": {
                "audited_by": "pending",
                "audit_version": "STANDARD.md",
                "audit_date": "PENDING",
                "grade": "PENDING",
                "audit_doc": f"AUDITS/{name}.md",
            },
        },
    }
    if kind_type == "forge":
        marketplace_entry["x-eidos"]["recommend"] = {
            "for_projects": ["plugin", "marketplace-entry", "company-distribution"],
            "pairs_with": ["foss-forge", "ship-forge", "mcp-forge"],
            "preflight_check": f"/{name}",
        }
    quality_gates = (
        "canonical source: name the source-owned repo/plugin before editing marketplace, cache, or installed copies",
        "duplicate scan: check local plugin roots, Eidos Marketplace, Codex cache, and Eidos global/local plugin stores for same-name or same-purpose copies",
        "single owner: keep durable behavior in the canonical source; generated bundles, caches, and installs are derived artifacts",
        "thin shims: Codex/Claude plugins and MCP shims should point to CLIs or shared libraries instead of copying business logic",
        "retire stale copies: remove or overwrite stale duplicates only after tests, Felix plugin doctor, and plugin validation pass",
    )
    return PluginDistributionPlan(
        source=root,
        name=name,
        description=description,
        kind_type=kind_type,
        signals=signals,
        required_distribution_files=(
            f"plugins/{name}/.claude-plugin/plugin.json",
            f"plugins/{name}/README.md",
            f"AUDITS/{name}.md",
            ".claude-plugin/marketplace.json entry",
            f"eidosagi.com/src/pages/tools/{name}.astro",
        ),
        marketplace_entry=marketplace_entry,
        website_path=f"src/pages/tools/{name}.astro",
        install_command=f"claude plugins install {name}@eidos-marketplace",
        blockers=tuple(blockers),
        warnings=warnings,
        quality_gates=quality_gates,
    )


def render_plugin_distribution_plan(
    plan: PluginDistributionPlan, *, as_json: bool = False
) -> str:
    payload = {
        "source": str(plan.source),
        "name": plan.name,
        "description": plan.description,
        "classification": {"type": plan.kind_type, "signals": list(plan.signals)},
        "required_distribution_files": list(plan.required_distribution_files),
        "marketplace_entry": plan.marketplace_entry,
        "website": {"path": plan.website_path, "install": plan.install_command},
        "blockers": list(plan.blockers),
        "warnings": list(plan.warnings),
        "quality_gates": list(plan.quality_gates),
        "agentic_instruction": _agentic_instruction_payload("plugin_plan"),
    }
    if as_json:
        return json.dumps(payload, indent=2)
    lines = [
        f"Felix plugin distribution plan: {plan.name}",
        "target: eidos-marketplace",
        f"source: {plan.source}",
        f"classification: {plan.kind_type}",
        f"signals: {', '.join(plan.signals)}",
        "",
        "Required files:",
    ]
    lines.extend(f"- {file_path}" for file_path in plan.required_distribution_files)
    lines.extend(
        [
            "",
            "Marketplace entry:",
            "```json",
            json.dumps(plan.marketplace_entry, indent=2),
            "```",
            "",
            "Website:",
        ]
    )
    lines.append(f"- path: {plan.website_path}")
    lines.append(f"- install: {plan.install_command}")
    _append_agentic_instruction(lines, "plugin_plan")
    lines.extend(["", "Quality and duplicate-code gates:"])
    lines.extend(f"- {gate}" for gate in plan.quality_gates)
    lines.extend(["", "Blockers:"])
    lines.extend(
        f"- {blocker}" for blocker in plan.blockers
    ) if plan.blockers else lines.append("- none")
    lines.extend(["", "Warnings:"])
    lines.extend(
        f"- {warning}" for warning in plan.warnings
    ) if plan.warnings else lines.append("- none")
    return "\n".join(lines)


def _substitute_plugin_root(value: str, root: Path) -> str:
    return (
        value.replace("${CLAUDE_PLUGIN_ROOT}", str(root))
        .replace("${CODEX_PLUGIN_ROOT}", str(root))
        .replace("$CLAUDE_PLUGIN_ROOT", str(root))
        .replace("$CODEX_PLUGIN_ROOT", str(root))
    )


def _mcp_servers(root: Path) -> dict[str, dict]:
    manifest = _load_plugin_json(root / ".mcp.json")
    if not manifest or manifest.get("_error"):
        return {}
    servers = manifest.get("mcpServers")
    return servers if isinstance(servers, dict) else {}


def _list_mcp_tools(root: Path, timeout_seconds: float = 5.0) -> tuple[str, ...]:
    tool_names: set[str] = set()
    payload = "\n".join(
        [
            json.dumps(
                {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}
            ),
            json.dumps(
                {"jsonrpc": "2.0", "method": "notifications/initialized", "params": {}}
            ),
            json.dumps(
                {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}
            ),
            "",
        ]
    )
    for server in _mcp_servers(root).values():
        command = server.get("command")
        if not isinstance(command, str) or not command:
            continue
        args = server.get("args") if isinstance(server.get("args"), list) else []
        cmd = [_substitute_plugin_root(command, root)]
        cmd.extend(_substitute_plugin_root(str(arg), root) for arg in args)
        try:
            result = subprocess.run(
                cmd,
                input=payload,
                cwd=root,
                check=False,
                capture_output=True,
                text=True,
                timeout=timeout_seconds,
            )
        except (OSError, subprocess.TimeoutExpired):
            continue
        for line in result.stdout.splitlines():
            try:
                message = json.loads(line)
            except json.JSONDecodeError:
                continue
            tools = message.get("result", {}).get("tools", [])
            if isinstance(tools, list):
                for tool in tools:
                    if isinstance(tool, dict) and isinstance(tool.get("name"), str):
                        tool_names.add(tool["name"])
    return tuple(sorted(tool_names))


def _skill_tool_references(root: Path, plugin_name: str) -> tuple[str, ...]:
    skills_root = root / "skills"
    if not skills_root.exists():
        return ()
    prefix = f"{normalize_plugin_name(plugin_name).replace('-', '_')}_"
    refs: set[str] = set()
    for path in skills_root.rglob("SKILL.md"):
        text = path.read_text(encoding="utf-8", errors="ignore")
        refs.update(
            token
            for token in re.findall(r"\b[a-z][a-z0-9]+_[a-z0-9_]+\b", text)
            if token.startswith(prefix)
        )
    return tuple(sorted(refs))


def plugin_doctor(source: Path) -> PluginDoctorReport:
    root = source.expanduser().resolve()
    plan = plugin_distribution_plan(root)
    tools = _list_mcp_tools(root)
    skill_refs = _skill_tool_references(root, plan.name)
    blockers = list(plan.blockers)
    warnings = list(plan.warnings)
    checks: list[PluginDoctorCheck] = [
        PluginDoctorCheck(
            "manifest",
            not plan.blockers,
            "distribution metadata is present"
            if not plan.blockers
            else "; ".join(plan.blockers),
        )
    ]

    has_mcp_manifest = bool(_mcp_servers(root))
    runtime_ok = (not has_mcp_manifest) or bool(tools)
    if has_mcp_manifest and not tools:
        blockers.append("MCP manifest exists but tools/list returned no tools")
    checks.append(
        PluginDoctorCheck(
            "runtime",
            runtime_ok,
            f"MCP tools: {', '.join(tools)}"
            if tools
            else (
                "no MCP server configured"
                if not has_mcp_manifest
                else "no MCP tools discovered"
            ),
        )
    )

    missing_refs = tuple(ref for ref in skill_refs if ref not in tools)
    discovery_ok = not missing_refs
    if missing_refs:
        blockers.append(
            f"skill references unavailable MCP tools: {', '.join(missing_refs)}"
        )
    checks.append(
        PluginDoctorCheck(
            "agent-discovery",
            discovery_ok,
            "skill tool references match MCP tools"
            if discovery_ok
            else f"missing tools: {', '.join(missing_refs)}",
        )
    )
    ok = all(check.ok for check in checks)
    return PluginDoctorReport(
        source=root,
        name=plan.name,
        ok=ok,
        checks=tuple(checks),
        tools=tools,
        skill_tool_references=skill_refs,
        blockers=tuple(blockers),
        warnings=tuple(warnings),
    )


def render_plugin_doctor(report: PluginDoctorReport, *, as_json: bool = False) -> str:
    payload = {
        "source": str(report.source),
        "name": report.name,
        "ok": report.ok,
        "checks": [
            {"name": check.name, "ok": check.ok, "detail": check.detail}
            for check in report.checks
        ],
        "tools": list(report.tools),
        "skill_tool_references": list(report.skill_tool_references),
        "blockers": list(report.blockers),
        "warnings": list(report.warnings),
        "agentic_instruction": _agentic_instruction_payload("plugin_doctor"),
    }
    if as_json:
        return json.dumps(payload, indent=2)
    lines = [
        f"Felix plugin doctor: {report.name}",
        f"source: {report.source}",
        f"verdict: {'PASS' if report.ok else 'FAIL'}",
        "",
        "Checks:",
    ]
    for check in report.checks:
        lines.append(
            f"- {check.name}: {'PASS' if check.ok else 'FAIL'} — {check.detail}"
        )
    lines.extend(["", "MCP tools:"])
    lines.extend(
        f"- {tool}" for tool in report.tools
    ) if report.tools else lines.append("- none")
    lines.extend(["", "Skill tool references:"])
    lines.extend(
        f"- {ref}" for ref in report.skill_tool_references
    ) if report.skill_tool_references else lines.append("- none")
    lines.extend(["", "Blockers:"])
    lines.extend(
        f"- {blocker}" for blocker in report.blockers
    ) if report.blockers else lines.append("- none")
    lines.extend(["", "Warnings:"])
    lines.extend(
        f"- {warning}" for warning in report.warnings
    ) if report.warnings else lines.append("- none")
    _append_agentic_instruction(lines, "plugin_doctor")
    return "\n".join(lines)


def cleanup_scan(roots: tuple[Path, ...] = DEFAULT_CLEANUP_ROOTS) -> CleanupScan:
    copies = tuple(
        sorted(
            _cleanup_copies(roots),
            key=lambda copy: (copy.slug, copy.surface, str(copy.path)),
        )
    )
    return CleanupScan(copies=copies, items=tuple(_cleanup_items(copies)))


def render_cleanup_scan(scan: CleanupScan, *, as_json: bool = False) -> str:
    payload = {
        "copies": [_cleanup_copy_payload(copy) for copy in scan.copies],
        "items": [_cleanup_item_payload(item) for item in scan.items],
        "agentic_instruction": _agentic_instruction_payload("cleanup_scan"),
    }
    if as_json:
        return json.dumps(payload, indent=2)
    lines = [
        "Felix cleanup scan",
        f"copies: {len(scan.copies)}",
        f"items: {len(scan.items)}",
        "",
        "Copies:",
    ]
    for copy in scan.copies:
        alias = f" alias={copy.alias}" if copy.alias else ""
        lines.append(f"- {copy.slug} [{copy.surface}]{alias}: {copy.path}")
    if scan.items:
        lines.extend(["", "Cleanup items:"])
        lines.extend(
            f"- {item.id} {item.priority} {item.kind}: {item.problem}"
            for item in scan.items
        )
    _append_agentic_instruction(lines, "cleanup_scan")
    return "\n".join(lines)


def render_cleanup_plan(scan: CleanupScan, *, as_json: bool = False) -> str:
    payload = {
        "items": [_cleanup_item_payload(item) for item in scan.items],
        "agentic_instruction": _agentic_instruction_payload("cleanup_plan"),
    }
    if as_json:
        return json.dumps(payload, indent=2)
    lines = ["Felix cleanup plan"]
    if not scan.items:
        lines.append("- no cleanup items found")
        _append_agentic_instruction(lines, "cleanup_plan")
        return "\n".join(lines)
    _append_agentic_instruction(lines, "cleanup_plan")
    for item in scan.items:
        lines.extend(
            [
                "",
                f"## {item.id} [{item.priority}] {item.kind}",
                f"slug: {item.slug}",
                f"problem: {item.problem}",
                f"impact: {item.impact}",
                f"proposed action: {item.proposed_action}",
                "paths:",
            ]
        )
        lines.extend(f"- {path}" for path in item.paths)
        lines.append("validation:")
        lines.extend(f"- {command}" for command in item.validation)
        lines.append(f"rollback: {item.rollback}")
        if item.apply_command:
            lines.append(f"apply: {' '.join(item.apply_command)}")
        if item.canonical_path is not None:
            lines.append(f"canonical source: {item.canonical_path}")
        if item.derived_paths:
            lines.append("derived copies:")
            lines.extend(f"- {path}" for path in item.derived_paths)
        if item.copy_status:
            lines.append("copy status:")
            lines.extend(f"- {status}" for status in item.copy_status)
        if item.suggested_commands:
            lines.append("suggested commands:")
            lines.extend(f"- {command}" for command in item.suggested_commands)
    return "\n".join(lines)


def cleanup_apply(
    item_id: str, *, confirm: bool, roots: tuple[Path, ...] = DEFAULT_CLEANUP_ROOTS
) -> dict:
    matches = [item for item in cleanup_scan(roots).items if item.id == item_id]
    if not matches:
        return {"ok": False, "item_id": item_id, "error": "cleanup item not found"}
    item = matches[0]
    if not confirm:
        return {
            "ok": False,
            "item_id": item_id,
            "error": "refusing to apply without --confirm",
            "proposed_action": item.proposed_action,
            "apply_command": list(item.apply_command),
        }
    if item.kind != "duplicate-live-install" or not item.apply_command:
        return {
            "ok": False,
            "item_id": item_id,
            "error": "cleanup item is not auto-applicable",
        }
    remove_path = Path(item.apply_command[-1]).expanduser().resolve()
    allowed_root = (Path.home() / ".eidos" / "plugins").resolve()
    if allowed_root not in remove_path.parents:
        return {
            "ok": False,
            "item_id": item_id,
            "error": f"refusing to remove outside {allowed_root}: {remove_path}",
        }
    if remove_path.exists():
        shutil.rmtree(remove_path)
    return {
        "ok": True,
        "item_id": item_id,
        "removed": str(remove_path),
        "validation": list(item.validation),
    }


def _cleanup_copies(roots: tuple[Path, ...]) -> list[CleanupPluginCopy]:
    dirs: set[Path] = set()
    for root in roots:
        if not root.exists():
            continue
        if root.name.startswith("repos-"):
            for child in root.iterdir():
                if child.is_dir() and child.name != "eidos-marketplace":
                    _collect_cleanup_markers(child, dirs, recursive=False)
            continue
        _collect_cleanup_markers(root, dirs, recursive=True)
    return [_cleanup_copy(directory) for directory in sorted(dirs)]


def _collect_cleanup_markers(root: Path, dirs: set[Path], *, recursive: bool) -> None:
    paths = root.rglob if recursive else root.glob
    for marker in (
        ".codex-plugin/plugin.json",
        ".claude-plugin/plugin.json",
        "plugin.yaml",
        ".mcp.json",
    ):
        for path in paths(marker):
            if "__pycache__" in path.parts or ".pytest_cache" in path.parts:
                continue
            dirs.add(
                path.parents[1]
                if marker in {".codex-plugin/plugin.json", ".claude-plugin/plugin.json"}
                else path.parent
            )


def _cleanup_copy(directory: Path) -> CleanupPluginCopy:
    manifest = _cleanup_manifest(directory)
    interface = manifest.get("interface", {})
    description = manifest.get("description")
    if not description and isinstance(interface, dict):
        description = interface.get("shortDescription", "")
    raw_slug = str(
        manifest.get("slug") or manifest.get("name") or directory.name
    ).strip()
    slug = normalize_plugin_name(raw_slug)
    return CleanupPluginCopy(
        name=slug,
        path=directory.resolve(),
        surface=_cleanup_surface(directory.resolve()),
        slug=slug,
        alias=str(manifest.get("alias") or "").strip(),
        description=str(description or "").strip(),
    )


def _cleanup_manifest(directory: Path) -> dict:
    if (directory / "plugin.yaml").is_file():
        try:
            import yaml

            data = (
                yaml.safe_load((directory / "plugin.yaml").read_text(encoding="utf-8"))
                or {}
            )
            if isinstance(data, dict):
                return data
        except Exception:
            pass
    for rel in (".codex-plugin/plugin.json", ".claude-plugin/plugin.json"):
        path = directory / rel
        if path.is_file():
            data = _load_plugin_json(path)
            if data:
                return data
    return {}


def _cleanup_surface(directory: Path) -> str:
    raw = str(directory)
    if "/.codex/plugins/cache/" in raw:
        return "codex-cache"
    if "/.eidos/plugins/" in raw:
        return "eidos-global"
    if "/eidos-marketplace/plugins/" in raw:
        return "marketplace"
    if re.search(r"/repos-[^/]+/[^/]+$", raw):
        return "source-repo"
    if raw.startswith(str(Path.home() / "plugins") + "/"):
        return "local-plugin"
    if "/plugins/" in raw:
        return "local-plugin"
    return "other"


def _cleanup_items(copies: tuple[CleanupPluginCopy, ...]) -> list[CleanupItem]:
    by_slug: dict[str, list[CleanupPluginCopy]] = {}
    for copy in copies:
        by_slug.setdefault(copy.slug, []).append(copy)
    items: list[CleanupItem] = []
    for slug, group in sorted(by_slug.items()):
        eidos_live = [copy for copy in group if copy.surface == "eidos-global"]
        if len(eidos_live) > 1:
            canonical = _canonical_eidos_copy(slug, eidos_live)
            for duplicate in eidos_live:
                if duplicate.path == canonical.path:
                    continue
                item_id = f"cleanup-{slug}-remove-{duplicate.path.name}"
                if _directories_equal(duplicate.path, canonical.path):
                    items.append(
                        CleanupItem(
                            id=item_id,
                            priority="P1",
                            kind="duplicate-live-install",
                            slug=slug,
                            problem=f"{duplicate.path} and {canonical.path} install the same plugin slug",
                            impact=f"live Eidos resolution may pick {duplicate.path.name} instead of the canonical-looking folder",
                            proposed_action=f"remove duplicate live install {duplicate.path}",
                            validation=(
                                f"eidos plugin show {slug}",
                                "eidos plugin list",
                            ),
                            rollback=f"restore with: cp -R {canonical.path} {duplicate.path}",
                            paths=(duplicate.path, canonical.path),
                            apply_command=("rm", "-rf", str(duplicate.path)),
                        )
                    )
                else:
                    items.append(
                        CleanupItem(
                            id=f"cleanup-{slug}-investigate-live-duplicates",
                            priority="P1",
                            kind="conflicting-live-install",
                            slug=slug,
                            problem=f"multiple live Eidos installs share slug {slug} but are not identical",
                            impact="Eidos may route to a stale or behaviorally different plugin",
                            proposed_action="compare files, choose canonical owner, sync or retire the noncanonical copy",
                            validation=(
                                f"eidos plugin show {slug}",
                                "eidos plugin list",
                            ),
                            rollback="copy retired directory back from backup if validation fails",
                            paths=tuple(copy.path for copy in eidos_live),
                        )
                    )
        elif len(group) > 1 and _unexpected_duplicate_surfaces(group):
            canonical = _infer_canonical_copy(slug, group)
            derived = tuple(copy for copy in group if copy.path != canonical.path)
            commands = _sync_commands(canonical, derived)
            copy_status = _copy_status(canonical, derived)
            items.append(
                CleanupItem(
                    id=f"cleanup-{slug}-sync-derived-copies",
                    priority="P3",
                    kind="source-derived-sync",
                    slug=slug,
                    problem=f"{len(group)} copies share slug/name {slug}",
                    impact="copies may be expected, but stale derived copies can route agents to old behavior",
                    proposed_action=f"treat {canonical.path} as canonical source, validate it, then sync or reinstall derived copies",
                    validation=(
                        f"felix plugin doctor {canonical.path}",
                        "plugin validation for derived plugin copies",
                    ),
                    rollback="no filesystem action proposed",
                    paths=tuple(copy.path for copy in group),
                    canonical_path=canonical.path,
                    derived_paths=tuple(copy.path for copy in derived),
                    copy_status=copy_status,
                    suggested_commands=commands,
                )
            )
    return sorted(
        items, key=lambda item: (item.priority, item.kind, item.slug, item.id)
    )


def _unexpected_duplicate_surfaces(group: list[CleanupPluginCopy]) -> bool:
    surfaces = {copy.surface for copy in group}
    expected_sets = (
        {"local-plugin", "codex-cache"},
        {"local-plugin", "marketplace"},
        {"local-plugin", "marketplace", "codex-cache"},
        {"local-plugin", "marketplace", "eidos-global"},
        {"local-plugin", "marketplace", "eidos-global", "codex-cache"},
    )
    return surfaces not in expected_sets


def _canonical_eidos_copy(
    slug: str, copies: list[CleanupPluginCopy]
) -> CleanupPluginCopy:
    for copy in copies:
        if copy.path.name == slug:
            return copy
    return sorted(copies, key=lambda copy: str(copy.path))[0]


def _infer_canonical_copy(
    slug: str, copies: list[CleanupPluginCopy]
) -> CleanupPluginCopy:
    source_repo = Path.home() / "repos-eidos-agi" / slug
    for copy in copies:
        if source_repo in (copy.path, *copy.path.parents):
            return copy
    for surface in (
        "source-repo",
        "local-plugin",
        "marketplace",
        "eidos-global",
        "codex-cache",
    ):
        candidates = [copy for copy in copies if copy.surface == surface]
        if candidates:
            return sorted(candidates, key=lambda copy: str(copy.path))[0]
    return sorted(copies, key=lambda copy: str(copy.path))[0]


def _sync_commands(
    canonical: CleanupPluginCopy, derived: tuple[CleanupPluginCopy, ...]
) -> tuple[str, ...]:
    commands = [f"felix plugin doctor {canonical.path}"]
    for copy in derived:
        if copy.surface in {
            "codex-cache",
            "marketplace",
            "local-plugin",
            "source-repo",
        }:
            commands.append(
                "rsync -a --delete --exclude '.git' --exclude '__pycache__' "
                f"{canonical.path}/ {copy.path}/"
            )
        elif copy.surface == "eidos-global":
            commands.append(
                f"eidos plugin install {canonical.path} --scope global --force"
            )
        else:
            commands.append(f"# inspect derived copy manually: {copy.path}")
    return tuple(commands)


def _copy_status(
    canonical: CleanupPluginCopy, derived: tuple[CleanupPluginCopy, ...]
) -> tuple[str, ...]:
    statuses: list[str] = []
    for copy in derived:
        if not copy.path.exists():
            statuses.append(f"missing: {copy.path}")
        elif _critical_plugin_files_equal(canonical.path, copy.path):
            statuses.append(f"critical-files-match: {copy.path}")
        else:
            statuses.append(f"different-or-stale: {copy.path}")
    return tuple(statuses)


def _critical_plugin_files_equal(left: Path, right: Path) -> bool:
    rels = {
        ".codex-plugin/plugin.json",
        ".claude-plugin/plugin.json",
        ".mcp.json",
        "plugin.yaml",
        "README.md",
        "CODEX-PLUGIN.md",
    }
    for root in (left, right):
        for folder in ("skills", "commands", "schemas", "adapters"):
            base = root / folder
            if base.exists():
                rels.update(
                    str(path.relative_to(root))
                    for path in base.rglob("*")
                    if path.is_file()
                )
    for rel in sorted(rels):
        left_file = left / rel
        right_file = right / rel
        if left_file.exists() != right_file.exists():
            return False
        if left_file.exists() and left_file.read_bytes() != right_file.read_bytes():
            return False
    return True


def _directories_equal(left: Path, right: Path) -> bool:
    return (
        subprocess.run(
            [
                "diff",
                "-qr",
                "--exclude=.git",
                "--exclude=__pycache__",
                "--exclude=.pytest_cache",
                str(left),
                str(right),
            ],
            text=True,
            capture_output=True,
        ).returncode
        == 0
    )


def _cleanup_copy_payload(copy: CleanupPluginCopy) -> dict:
    return {
        "name": copy.name,
        "slug": copy.slug,
        "alias": copy.alias,
        "description": copy.description,
        "surface": copy.surface,
        "path": str(copy.path),
    }


def _cleanup_item_payload(item: CleanupItem) -> dict:
    return {
        "id": item.id,
        "priority": item.priority,
        "kind": item.kind,
        "slug": item.slug,
        "problem": item.problem,
        "impact": item.impact,
        "proposed_action": item.proposed_action,
        "validation": list(item.validation),
        "rollback": item.rollback,
        "paths": [str(path) for path in item.paths],
        "apply_command": list(item.apply_command),
        "canonical_path": str(item.canonical_path)
        if item.canonical_path is not None
        else None,
        "derived_paths": [str(path) for path in item.derived_paths],
        "copy_status": list(item.copy_status),
        "suggested_commands": list(item.suggested_commands),
    }


def _title_for(agent_name: str) -> str:
    return " ".join(
        part.capitalize() for part in normalize_agent_name(agent_name).split("-")
    )


def scaffold_files(name: str, root: Path | None = None) -> tuple[ScaffoldFile, ...]:
    agent_name = normalize_agent_name(name)
    package_name = package_name_for(agent_name)
    title = _title_for(agent_name)
    target = (root or Path.cwd() / agent_name).resolve()
    cli_template = (
        (AGENT_TEMPLATE_ROOT / "cli.py")
        .read_text(encoding="utf-8")
        .replace('prog="<agent-cli>"', f'prog="{agent_name}"')
    )
    files = (
        ScaffoldFile(
            target / "AGENTS.md", AGENT_WAKEUP_TEMPLATE.read_text(encoding="utf-8")
        ),
        ScaffoldFile(
            target / "README.md",
            "\n".join(
                [
                    f"# {title}",
                    "",
                    f"{title} is a Felix-built agent CLI.",
                    "",
                    "## Commands",
                    "",
                    "```bash",
                    f"{agent_name} --help",
                    f"{agent_name} agentic-context-source",
                    f'{agent_name} agent "describe the work"',
                    "```",
                    "",
                    "## Agentic Intelligence",
                    "",
                    "This agent follows the Felix standards: thinking, tools, memory, coordination, and goal orientation.",
                    "Memory is substrate, tools are evidence, and work is framed as `have / want / don't want`.",
                    "",
                ]
            ),
        ),
        ScaffoldFile(
            target / "pyproject.toml",
            "\n".join(
                [
                    "[build-system]",
                    'requires = ["setuptools>=69", "wheel"]',
                    'build-backend = "setuptools.build_meta"',
                    "",
                    "[project]",
                    f'name = "{agent_name}"',
                    'version = "0.1.0"',
                    f'description = "{title} agent CLI"',
                    'requires-python = ">=3.12"',
                    "dependencies = []",
                    "",
                    "[project.scripts]",
                    f'{agent_name} = "{package_name}.cli:main"',
                    "",
                    "[tool.setuptools.packages.find]",
                    'include = ["' + package_name + '*"]',
                    "",
                ]
            ),
        ),
        ScaffoldFile(
            target / package_name / "__init__.py", '"""Felix-built agent package."""\n'
        ),
        ScaffoldFile(
            target / package_name / "agentic_context.py",
            (AGENT_TEMPLATE_ROOT / "agentic_context.py").read_text(encoding="utf-8"),
        ),
        ScaffoldFile(target / package_name / "cli.py", cli_template),
        ScaffoldFile(
            target / "tests" / "test_cli.py",
            "\n".join(
                [
                    f"from {package_name}.cli import main",
                    "",
                    "",
                    "def test_agentic_context_source(capsys):",
                    '    assert main(["agentic-context-source"]) == 0',
                    "    output = capsys.readouterr().out",
                    '    assert "gist.githubusercontent.com" in output',
                    "",
                    "",
                    "def test_agent_brief(capsys):",
                    '    assert main(["agent", "test work"]) == 0',
                    "    output = capsys.readouterr().out",
                    '    assert "Have:" in output',
                    '    assert "Want:" in output',
                    '    assert "Don\'t want:" in output',
                    "",
                ]
            ),
        ),
        ScaffoldFile(
            target / "tests" / "test_brand_safety.py",
            "\n".join(
                [
                    "from pathlib import Path",
                    "",
                    "",
                    'FORBIDDEN_REFERENCES = ("fix" + "-it", "fix" + " it", "fix" + "it", "wreck" + "-it", "wreck" + " it", "ral" + "ph", "dis" + "ney", "felix " + "jr")',
                    'IGNORED_PARTS = {".git", ".pytest_cache", ".ruff_cache", ".venv", "__pycache__"}',
                    'TEXT_SUFFIXES = {"", ".md", ".py", ".toml", ".txt"}',
                    "",
                    "",
                    "def test_repo_avoids_protected_brand_references():",
                    "    root = Path(__file__).resolve().parents[1]",
                    "    files = [",
                    "        path",
                    '        for path in root.rglob("*")',
                    "        if path.is_file()",
                    "        and path.suffix in TEXT_SUFFIXES",
                    "        and path != Path(__file__)",
                    "        and not any(part in IGNORED_PARTS for part in path.parts)",
                    "    ]",
                    '    text = "\\n".join(path.read_text(encoding="utf-8").lower() for path in files)',
                    "",
                    "    assert not any(reference in text for reference in FORBIDDEN_REFERENCES)",
                    "",
                ]
            ),
        ),
        ScaffoldFile(
            target / "wiki" / agent_name / "wiki" / "index.md",
            f"---\ntitle: {title} Wiki\n---\n\n# {title} Wiki\n\nStart here for durable agent memory.\n",
        ),
        ScaffoldFile(
            target / "wiki" / agent_name / "wiki" / "north-stars.md",
            f"---\ntitle: {title} North Stars\n---\n\n# {title} North Stars\n\n- Keep the agent simple, useful, and oriented around its work.\n",
        ),
        ScaffoldFile(
            target / "wiki" / agent_name / "wiki" / "self-improvement-loop.md",
            f"---\ntitle: {title} Self-Improvement Loop\n---\n\n# {title} Self-Improvement Loop\n\nWhen this agent learns something durable, update the wiki, task list, tests, and CLI behavior as needed.\n",
        ),
        ScaffoldFile(
            target
            / "wiki"
            / agent_name
            / "projects"
            / "main"
            / "tasks"
            / "001-bootstrap.md",
            f"---\ntitle: Bootstrap {title}\nstatus: todo\npriority: high\n---\n\n# Bootstrap {title}\n\nVerify CLI, wiki, tasks, tests, install, and router entry.\n",
        ),
        ScaffoldFile(
            target / "assets" / f"{agent_name}-image-prompt.md",
            f'Create an original mascot or identity image for an open-source CLI named {title}. Include the exact readable wordmark "{title}" prominently. Do not resemble existing characters, brands, mascots, logos, or protected designs.\n',
        ),
    )
    return files


def scaffold(
    name: str, root: Path | None = None, *, write: bool = False, force: bool = False
) -> ScaffoldResult:
    files = scaffold_files(name, root=root)
    target = files[0].path.parent
    skipped = tuple(file.path for file in files if file.path.exists() and not force)
    if write:
        if skipped:
            return ScaffoldResult(target, files, wrote=False, skipped=skipped)
        for file in files:
            file.path.parent.mkdir(parents=True, exist_ok=True)
            file.path.write_text(file.content, encoding="utf-8")
    return ScaffoldResult(target, files, wrote=write, skipped=())


def render_scaffold_result(result: ScaffoldResult) -> str:
    mode = "WRITE" if result.wrote else "DRY RUN"
    lines = [f"Felix scaffold: {mode}", f"target: {result.root}", ""]
    if result.skipped:
        lines.append("Skipped existing files; rerun with --force to overwrite:")
        lines.extend(f"- {path}" for path in result.skipped)
        return "\n".join(lines)
    lines.append("Files:")
    lines.extend(f"- {file.path}" for file in result.files)
    if not result.wrote:
        lines.extend(["", "No files written. Rerun with --write to create them."])
    return "\n".join(lines)


def roadmap() -> str:
    return "\n".join(
        [
            "Felix roadmap",
            "0. Keep Felix agentic-first: design capability, judgment, memory, tools, coordination, goals, boundaries, and proof before software shape.",
            "0a. Add duplicate cleanup to plugin work: canonical source, duplicate scan, derived-copy sync, stale-copy retirement, and no copied business logic.",
            "1. Keep the agent registry canonical and source-backed.",
            "2. Scaffold Knox with biometric unlock and strict secret-handling rules.",
            "3. Scaffold Capcom with interruption policy, channel routing, and acknowledgement tracking.",
            "4. Scaffold Dewey as the AI librarian for local indexed context retrieval and token-cost reduction.",
            "5. Add `felix audit` to verify each agent has CLI, wiki/docs, tasks, tests, install, git remote.",
            "6. Use `felix scaffold agent-name` to create the standard repo skeleton.",
            "6a. Run `felix interview agent-name` before scaffolding so role, overlap, constraints, and proof are clear.",
            "6b. For user-specific private maintainer instances, install into the user's personal repo area.",
            "6c. Add an agentic-context command or equivalent startup hook that fetches the latest agentic intelligence gist before the LLM thinks.",
            "6d. Make agent commands ask for have/want/don't-want and reconcile tool outputs as evidence.",
            "6e. Use the Python agent CLI template for generated CLIs.",
            "7. Add AGENTS.md wakeup files to scaffolds so fresh LLMs read memory before thinking.",
            "8. Add agent identity image prompts to scaffolds so new agents have original visual identity.",
            "9. Run brand-safety audits so protected references do not creep into public docs, prompts, or scaffolds.",
            "10. Add repair playbooks for broken installs, stale wikis, missing tasks, and unpushed repos.",
            "11. Add an agent adapter layer so checks and repairs compose across repo/wiki/task layouts.",
            "12. Subconscious primitive: optional layer for judgment-shaped agents only. Use `felix subconscious criteria` for gating, `felix subconscious assess <name>` for per-agent fit, `felix subconscious template` for ingredients. Reference instance is leinad. Promotion to standard requires a second proven adopter.",
        ]
    )


def doctor() -> list[str]:
    findings: list[str] = []
    for binary in ("git", "gh"):
        path = shutil.which(binary)
        status = "ok" if path else "missing"
        findings.append(f"{binary}: {status}{f' ({path})' if path else ''}")
    scridos = shutil.which("scridos")
    findings.append(
        f"scridos: {'ok' if scridos else 'optional-missing'}"
        f"{f' ({scridos})' if scridos else ' (Eidos wiki/task adapter; only required for Scridos-backed repos)'}"
    )
    findings.append(f"wiki: {'ok' if WIKI_ROOT.exists() else 'missing'} ({WIKI_ROOT})")
    return findings


def check_commands() -> tuple[tuple[str, ...], ...]:
    return (
        ("python", "-m", "pytest", "-q"),
        ("ruff", "check", "."),
        ("scridos", "lint", "wiki/felix"),
        ("python", "-m", "felix.cli", "brand-safety"),
        ("python", "-m", "felix.cli", "self"),
    )


def check_environment() -> dict[str, str]:
    env = os.environ.copy()
    temp_root = Path(tempfile.gettempdir()) / "felix-check"

    pytest_opts = env.get("PYTEST_ADDOPTS", "")
    if "no:cacheprovider" not in pytest_opts.split():
        env["PYTEST_ADDOPTS"] = f"{pytest_opts} -p no:cacheprovider".strip()

    env.setdefault("RUFF_CACHE_DIR", str(temp_root / "ruff-cache"))
    env.setdefault("XDG_CACHE_HOME", str(temp_root / "xdg-cache"))
    return env


def run_checks() -> int:
    worst_exit_code = 0
    env = check_environment()
    for command in check_commands():
        print(f"$ {' '.join(command)}", flush=True)
        result = subprocess.run(command, cwd=REPO_ROOT, env=env, check=False)
        if result.returncode != 0:
            worst_exit_code = result.returncode
    return worst_exit_code


def self_checks() -> tuple[SelfCheck, ...]:
    checks = [
        SelfCheck("repo_name", REPO_ROOT.name == "felix", str(REPO_ROOT)),
        SelfCheck("agents", (REPO_ROOT / "AGENTS.md").exists(), "AGENTS.md"),
        SelfCheck("claude", (REPO_ROOT / "CLAUDE.md").exists(), "CLAUDE.md"),
        SelfCheck("readme", (REPO_ROOT / "README.md").exists(), "README.md"),
        SelfCheck("license", (REPO_ROOT / "LICENSE").exists(), "LICENSE"),
        SelfCheck("changelog", (REPO_ROOT / "CHANGELOG.md").exists(), "CHANGELOG.md"),
        SelfCheck(
            "contributing", (REPO_ROOT / "CONTRIBUTING.md").exists(), "CONTRIBUTING.md"
        ),
        SelfCheck("security", (REPO_ROOT / "SECURITY.md").exists(), "SECURITY.md"),
        SelfCheck(
            "code_of_conduct",
            (REPO_ROOT / "CODE_OF_CONDUCT.md").exists(),
            "CODE_OF_CONDUCT.md",
        ),
        SelfCheck(
            "ci",
            (REPO_ROOT / ".github" / "workflows" / "ci.yml").exists(),
            ".github/workflows/ci.yml",
        ),
        SelfCheck(
            "mascot",
            (REPO_ROOT / "assets" / "felix-mascot.png").exists(),
            "assets/felix-mascot.png",
        ),
        SelfCheck("wiki", WIKI_ROOT.exists(), str(WIKI_ROOT)),
        SelfCheck(
            "task_list",
            (WIKI_ROOT / "projects" / "agent-platform" / "tasks").exists(),
            "Scridos task list",
        ),
    ]
    return tuple(checks)


def render_self_checks() -> str:
    checks = self_checks()
    status = "PASS" if all(check.ok for check in checks) else "FAIL"
    lines = [f"Felix self-audit: {status}", ""]
    for check in checks:
        marker = "ok" if check.ok else "missing"
        lines.append(f"- {check.name}: {marker} ({check.detail})")
    return "\n".join(lines)


def scaffold_plan(name: str) -> str:
    agent_name = name.lower().strip()
    lines = [
        f"Scaffold plan for {agent_name}",
        f"- run `felix interview {agent_name}` before writing files",
        "- define the agentic capability first: judgment, memory, tools, coordination, goals, boundaries, and proof",
        "- treat setup as the highest-leverage decision: decide ontology, autonomy, coupling, memory, source-of-truth, run mode, and proof before writing files",
        f"- create a canonical repo for {agent_name} unless the interview proves it is only a narrow embedded project tool",
        "- choose the agent topology: free agent, specialist, embedded tool, org-chart role, router, auditor, librarian, communicator, or operator",
        "- if it has relationships, document requester, owner, peers, downstream consumers, and escalation path",
        "- choose the knowledge home: repo wiki/docs, central wiki section, or parent-project docs",
        "- choose the task home: repo task list, central project/task system, or parent-project tasks",
        "- choose the live-state owner for catalogs, probes, learned facts, and operational status",
        "- choose the run mode: source checkout, editable install, packaged install, or project-local invocation",
        "- write a decision record: considered options, agent recommendation, human choice, coupling risk, drift risk, reversibility, migration path, ownership, and proof",
        "- choose public or private visibility explicitly",
        "- add AGENTS.md wakeup file at repo root",
        "- add Python CLI package and tests",
        "- add or link durable wiki/docs with north-stars and self-improvement loop",
        "- add or link project, milestones, and tasks",
        "- add assets/ with an original agent identity image prompt and optional generated image",
        "- add an `agentic-context` CLI command or startup hook that fetches the latest agentic intelligence gist",
        "- add agent command framing around have, want, and don't want",
        "- make tool outputs evidence to reconcile, not verdicts to parrot",
        "- add brand-safety test coverage for protected references",
        f"- copy the Python agent CLI template from {AGENT_TEMPLATE_ROOT.relative_to(REPO_ROOT)}",
        "- use `felix scaffold <name>` for dry-run-first repo generation",
        "- verify the selected run mode and `--help`",
        "- teach the chosen router/orchestrator how to route to it",
        "- commit and push",
    ]
    if agent_name == "knox":
        lines.extend(
            [
                "- implement Touch ID backed unlock through macOS security boundary",
                "- store only secret metadata and vault references in wiki/Git",
                "- require explicit confirmation before reveal/copy/use",
            ]
        )
    if agent_name == "capcom":
        lines.extend(
            [
                "- define urgency levels, quiet hours, channels, escalation, and acknowledgement",
                "- integrate with the configured task/project system as source context",
                "- log contact attempts without leaking sensitive content unnecessarily",
            ]
        )
    if agent_name == "dewey":
        lines.extend(
            [
                "- study Code Context Engine as an initial backend candidate",
                "- index local repos, docs, transcripts, and wiki pages without cloud dependency",
                "- expose retrieval commands that return small source-backed context packets",
                "- track input-token savings and stale-index risks",
                "- integrate with Felix audits and the configured router/orchestrator without becoming a general assistant",
            ]
        )
    assessment = assess_subconscious_fit(agent_name)
    marker = {
        "fit": "consider adopting",
        "evaluate": "interview to decide",
        "skip": "do not adopt",
    }.get(assessment.recommendation, "evaluate")
    lines.append(
        f"- subconscious primitive: {marker} ({assessment.reasoning}). "
        "Run `felix subconscious criteria` for gating, `felix subconscious template` for ingredients."
    )
    return "\n".join(lines)
