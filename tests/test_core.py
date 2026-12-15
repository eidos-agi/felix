import json
import subprocess
import venv
from pathlib import Path

from felix.core import (
    agentic_context_source,
    agent_template_files,
    assess_subconscious_fit,
    audit_brand_safety,
    check_commands,
    check_environment,
    cleanup_apply,
    cleanup_scan,
    doctor,
    find_agent,
    list_agents,
    plugin_doctor,
    plugin_distribution_plan,
    render_agent_template,
    render_brand_safety,
    render_cleanup_plan,
    render_cleanup_scan,
    render_agent_interview,
    render_plugin_doctor,
    render_plugin_distribution_plan,
    render_scaffold_result,
    render_self_checks,
    render_subconscious_assessment,
    render_subconscious_criteria,
    render_subconscious_template,
    roadmap,
    scaffold,
    scaffold_files,
    scaffold_plan,
    self_checks,
    standards,
    subconscious_criteria,
    subconscious_primitive_ingredients,
)


REPO_ROOT = Path(__file__).resolve().parents[1]


def test_agent_registry_includes_planned_agents():
    names = {agent.name for agent in list_agents()}

    assert {"felix", "knox", "capcom", "dewey", "reeves", "leinad", "scry", "surfari"} <= names


def test_find_agent_returns_boundary():
    agent = find_agent("knox")

    assert agent.status == "registered"
    assert "secrets" in agent.role


def test_standards_require_wiki_and_tasks():
    text = "\n".join(standards())

    assert "agentic capability before software artifact" in text
    assert "judgment, memory, tools, coordination, goals, boundaries, and proof" in text
    assert "canonical-source discipline" in text
    assert "duplicate cleanup discipline" in text
    assert "no duplicated-code doctrine" in text
    assert "repo-native wiki" in text
    assert "task list" in text
    assert "abstract agent interface" in text
    assert "open-source health files" in text
    assert "AGENTS.md wakeup file" in text
    assert "original agent identity image" in text
    assert "visible agent name" in text
    assert "agentic intelligence context injection" in text
    assert "have, want, and don't want" in text
    assert "tools as evidence" in text
    assert "thinking, tools, memory, coordination" in text
    assert "memory as thinking substrate" in text
    assert "North Star goal-orientation" in text
    assert "brand-safety scan" in text
    assert "pre-scaffold interview" in text
    assert "setup-first discipline" in text


def test_roadmap_prioritizes_knox_then_capcom():
    text = roadmap()

    assert "agentic-first" in text
    assert "before software shape" in text
    assert "duplicate cleanup" in text
    assert "no copied business logic" in text
    assert "Scaffold Knox" in text
    assert "Scaffold Capcom" in text
    assert "Scaffold Dewey" in text
    assert "agent identity image prompts" in text
    assert "agentic intelligence gist" in text
    assert "have/want/don't-want" in text
    assert "Python agent CLI template" in text
    assert "AGENTS.md wakeup files" in text
    assert "felix scaffold agent-name" in text
    assert "felix interview agent-name" in text
    assert "brand-safety audits" in text


def test_scaffold_plan_specializes_knox_and_capcom():
    assert "Touch ID" in scaffold_plan("knox")
    assert "acknowledgement" in scaffold_plan("capcom")
    assert "Code Context Engine" in scaffold_plan("dewey")
    assert "agentic-context" in scaffold_plan("knox")
    assert "felix interview knox" in scaffold_plan("knox")
    assert "highest-leverage decision" in scaffold_plan("knox")
    assert "define the agentic capability first" in scaffold_plan("knox")
    assert "choose the agent topology" in scaffold_plan("knox")
    assert "choose the knowledge home" in scaffold_plan("knox")
    assert "choose the run mode" in scaffold_plan("knox")
    assert "write a decision record" in scaffold_plan("knox")
    assert "AGENTS.md wakeup file" in scaffold_plan("knox")
    assert "have, want, and don't want" in scaffold_plan("knox")
    assert "evidence to reconcile" in scaffold_plan("knox")
    assert "brand-safety test coverage" in scaffold_plan("knox")
    assert "templates/python-agent-cli" in scaffold_plan("knox")
    assert "felix scaffold <name>" in scaffold_plan("knox")


def test_doctor_reports_wiki():
    assert any(line.startswith("wiki:") for line in doctor())
    assert any(line.startswith("scridos:") and ("ok" in line or "optional-missing" in line) for line in doctor())


def test_self_checks_cover_foss_and_mascot():
    names = {check.name for check in self_checks()}

    assert {"agents", "claude", "license", "changelog", "contributing", "security", "mascot", "task_list"} <= names
    assert "Felix self-audit:" in render_self_checks()
    assert any(check.detail == "assets/felix-mascot.png" for check in self_checks())


def test_check_commands_capture_maintenance_loop():
    commands = {" ".join(command) for command in check_commands()}

    assert "python -m pytest -q" in commands
    assert "ruff check ." in commands
    assert "scridos lint wiki/felix" in commands
    assert "python -m felix.cli brand-safety" in commands
    assert "python -m felix.cli self" in commands


def test_check_environment_is_agent_sandbox_safe(monkeypatch, tmp_path):
    monkeypatch.setenv("TMPDIR", str(tmp_path))
    monkeypatch.delenv("PYTEST_ADDOPTS", raising=False)
    monkeypatch.delenv("RUFF_CACHE_DIR", raising=False)
    monkeypatch.delenv("XDG_CACHE_HOME", raising=False)

    env = check_environment()

    assert "no:cacheprovider" in env["PYTEST_ADDOPTS"]
    assert "felix-check" in env["RUFF_CACHE_DIR"]
    assert "felix-check" in env["XDG_CACHE_HOME"]
    assert not env["RUFF_CACHE_DIR"].startswith(str(REPO_ROOT))
    assert not env["XDG_CACHE_HOME"].startswith(str(REPO_ROOT))


def test_agentic_context_source_is_live_gist_url():
    source = agentic_context_source()

    assert "gist.githubusercontent.com/dshanklin-bv/0ea9eae3845566a255f4fe9e0bf21590/raw/agentic_intelligence.md" in source


def test_agent_template_files_exist_and_encode_agent_shape():
    files = agent_template_files()
    text = "\n".join(path.read_text(encoding="utf-8") for path in files)

    assert all(path.exists() for path in files)
    assert "agentic-context" in text
    assert "agentic-context-source" in text
    assert "Agents Wakeup" in text
    assert "Read First" in text
    assert "agent" in text
    assert "Have:" in text
    assert "Want:" in text
    assert "Don't want:" in text
    assert "evidence to reconcile" in text
    assert "memory is substrate" in text
    assert "outputs are evidence" in text


def test_agent_interview_names_role_boundary_and_overlap():
    text = render_agent_interview("sage", purpose="Sage Intacct maintenance CLI")

    assert "Felix agent interview: Sage" in text
    assert "Do not scaffold yet" in text
    assert "Setup principle" in text
    assert "highest-leverage decision" in text
    assert "Role boundary" in text
    assert "What topology fits this agent" in text
    assert "Where do durable knowledge, task execution, live state, and learned facts belong" in text
    assert "Should the CLI run from source checkout" in text
    assert "Which option does the agent recommend" in text
    assert "What does the human choose or override" in text
    assert "Have / want / don't want" in text
    assert "What should `doctor` check?" in text
    assert "What CLI verbs should exist" in text
    assert "Known-agent overlap check" in text
    assert "felix scaffold sage" in text


def test_agent_interview_detects_registered_overlap():
    text = render_agent_interview("knox", purpose="secrets and access")

    assert "possible overlap: knox" in text


def test_agent_interview_ignores_generic_overlap_words():
    text = render_agent_interview("tasks", purpose="repo wiki build helper")

    assert "no obvious registered-agent overlap" in text


def test_scaffold_dry_run_lists_generated_repo_files(tmp_path):
    target = tmp_path / "test-agent"
    result = scaffold("Test Agent", root=target)
    output = render_scaffold_result(result)
    paths = {file.path.relative_to(target) for file in result.files}

    assert result.root == target.resolve()
    assert not result.wrote
    assert not target.exists()
    assert "DRY RUN" in output
    assert "No files written" in output
    assert {
        Path("AGENTS.md"),
        Path("README.md"),
        Path("pyproject.toml"),
        Path("test_agent/cli.py"),
        Path("test_agent/agentic_context.py"),
        Path("tests/test_cli.py"),
        Path("tests/test_brand_safety.py"),
        Path("wiki/test-agent/wiki/index.md"),
        Path("assets/test-agent-image-prompt.md"),
    } <= paths


def test_scaffold_write_creates_installable_cli_skeleton(tmp_path):
    target = tmp_path / "demo-agent"
    result = scaffold("demo-agent", root=target, write=True)

    assert result.wrote
    assert (target / "AGENTS.md").exists()
    assert (target / "demo_agent" / "cli.py").exists()
    assert (target / "pyproject.toml").read_text(encoding="utf-8").count("demo-agent") >= 2
    assert 'prog="demo-agent"' in (target / "demo_agent" / "cli.py").read_text(encoding="utf-8")


def test_scaffold_installs_and_runs_generated_cli_and_tests(tmp_path):
    target = tmp_path / "demo-agent"
    assert scaffold("demo-agent", root=target, write=True).wrote

    environment = tmp_path / "venv"
    venv.EnvBuilder(with_pip=True, system_site_packages=True).create(environment)
    python = environment / "bin" / "python"
    command = [str(python), "-m"]
    subprocess.run(
        [*command, "pip", "install", "--no-build-isolation", "--no-deps", "-e", str(target)],
        check=True,
        capture_output=True,
        text=True,
    )
    result = subprocess.run(
        [str(environment / "bin" / "demo-agent"), "agent", "smoke test"],
        check=True,
        capture_output=True,
        text=True,
    )
    assert "Agent brief" in result.stdout
    subprocess.run(
        [*command, "pytest", "-q", "tests"],
        cwd=target,
        check=True,
        capture_output=True,
        text=True,
    )


def test_scaffold_refuses_to_overwrite_without_force(tmp_path):
    target = tmp_path / "demo-agent"
    scaffold("demo-agent", root=target, write=True)
    result = scaffold("demo-agent", root=target, write=True)

    assert not result.wrote
    assert result.skipped


def test_scaffold_files_normalize_names(tmp_path):
    files = scaffold_files("Demo Agent!", root=tmp_path / "demo-agent")
    paths = {file.path for file in files}

    assert tmp_path / "demo-agent" / "demo_agent" / "cli.py" in paths


def test_public_repo_avoids_protected_felix_references():
    assert not audit_brand_safety(REPO_ROOT)
    assert "PASS" in render_brand_safety(REPO_ROOT)


def test_brand_safety_reports_findings(tmp_path):
    risky_file = tmp_path / "README.md"
    risky_file.write_text("This mentions a risky " + "fix" + "-it" + " phrase.", encoding="utf-8")
    findings = audit_brand_safety(tmp_path)

    assert len(findings) == 1
    assert findings[0].path == risky_file
    assert "FAIL" in render_brand_safety(tmp_path)


def test_brand_safety_ignores_binary_like_extensionless_files(tmp_path):
    binary_file = tmp_path / "binary-ish"
    binary_file.write_bytes(b"\xff\xfe\x00\x81not text")

    assert audit_brand_safety(tmp_path) == ()


def test_plugin_distribution_plan_classifies_codex_skill_plugin_as_forge(tmp_path):
    plugin_root = tmp_path / "Rhea Local"
    (plugin_root / ".codex-plugin").mkdir(parents=True)
    (plugin_root / "skills" / "rhea").mkdir(parents=True)
    (plugin_root / ".codex-plugin" / "plugin.json").write_text(
        '{"name":"Rhea Local","description":"Rhea MCP tools for sovereign model routing."}',
        encoding="utf-8",
    )
    (plugin_root / "README.md").write_text("# Rhea Local\n", encoding="utf-8")
    (plugin_root / "LICENSE").write_text("MIT\n", encoding="utf-8")

    plan = plugin_distribution_plan(plugin_root)

    assert plan.name == "rhea-local"
    assert plan.kind_type == "forge"
    assert "ships_skills" in plan.signals
    assert "plugins/rhea-local/.claude-plugin/plugin.json" in plan.required_distribution_files
    assert plan.marketplace_entry["x-eidos"]["kind"]["type"] == "forge"
    assert plan.install_command == "claude plugins install rhea-local@eidos-marketplace"
    assert any("duplicate scan" in gate for gate in plan.quality_gates)
    assert any("thin shims" in gate for gate in plan.quality_gates)
    assert not plan.blockers


def test_plugin_distribution_plan_marks_missing_distribution_health(tmp_path):
    plugin_root = tmp_path / "tiny-plugin"
    plugin_root.mkdir()

    plan = plugin_distribution_plan(plugin_root)
    output = render_plugin_distribution_plan(plan)

    assert plan.kind_type == "tool"
    assert "missing README.md" in plan.blockers
    assert "missing LICENSE" in plan.blockers
    assert plan.marketplace_entry["license"] == "TBD"
    assert "Felix plugin distribution plan: tiny-plugin" in output
    assert "eidosagi.com/src/pages/tools/tiny-plugin.astro" in output
    assert "Agentic instruction:" in output
    assert "define the agentic capability before choosing plugin shape" in output
    assert "Quality and duplicate-code gates:" in output
    assert "canonical source" in output
    assert "keep Codex/Claude plugins and MCP shims thin" in output
    assert "retire stale copies" in output


def test_plugin_distribution_plan_json_output_is_machine_readable(tmp_path):
    plugin_root = tmp_path / "codex-tool"
    (plugin_root / ".codex-plugin").mkdir(parents=True)
    (plugin_root / ".codex-plugin" / "plugin.json").write_text(
        '{"name":"codex-tool","interface":{"shortDescription":"Codex tool."}}',
        encoding="utf-8",
    )

    payload = render_plugin_distribution_plan(plugin_distribution_plan(plugin_root), as_json=True)

    assert '"name": "codex-tool"' in payload
    assert '"target"' not in payload
    assert '"marketplace_entry"' in payload
    assert '"quality_gates"' in payload
    assert '"agentic_instruction"' in payload


def test_cleanup_scan_finds_duplicate_live_install(tmp_path, monkeypatch):
    home = tmp_path / "home"
    live = home / ".eidos" / "plugins"
    canonical = live / "promote-task-to-child-eidos"
    duplicate = live / "draft"
    canonical.mkdir(parents=True)
    duplicate.mkdir()
    manifest = "slug: promote-task-to-child-eidos\nalias: promote\nversion: 0.1.0\n"
    playbook = "# Promote\n"
    (canonical / "plugin.yaml").write_text(manifest, encoding="utf-8")
    (canonical / "playbook.md").write_text(playbook, encoding="utf-8")
    (duplicate / "plugin.yaml").write_text(manifest, encoding="utf-8")
    (duplicate / "playbook.md").write_text(playbook, encoding="utf-8")
    monkeypatch.setattr("felix.core.DEFAULT_CLEANUP_ROOTS", (live,))

    scan = cleanup_scan((live,))
    scan_text = render_cleanup_scan(scan)
    plan = render_cleanup_plan(scan)

    assert any(item.kind == "duplicate-live-install" for item in scan.items)
    assert "Agentic instruction:" in scan_text
    assert "scan is inventory only" in scan_text
    assert "cleanup-promote-task-to-child-eidos-remove-draft" in plan
    assert "rm -rf" in plan


def test_cleanup_apply_requires_confirm_and_removes_safe_duplicate(tmp_path, monkeypatch):
    home = tmp_path / "home"
    live = home / ".eidos" / "plugins"
    canonical = live / "promote-task-to-child-eidos"
    duplicate = live / "draft"
    canonical.mkdir(parents=True)
    duplicate.mkdir()
    manifest = "slug: promote-task-to-child-eidos\nalias: promote\nversion: 0.1.0\n"
    (canonical / "plugin.yaml").write_text(manifest, encoding="utf-8")
    (duplicate / "plugin.yaml").write_text(manifest, encoding="utf-8")
    monkeypatch.setattr(Path, "home", staticmethod(lambda: home))
    item_id = "cleanup-promote-task-to-child-eidos-remove-draft"

    refused = cleanup_apply(item_id, confirm=False, roots=(live,))
    applied = cleanup_apply(item_id, confirm=True, roots=(live,))

    assert refused["ok"] is False
    assert applied["ok"] is True
    assert not duplicate.exists()


def test_cleanup_plan_suggests_canonical_source_and_sync_commands(tmp_path):
    roots = tmp_path / "roots"
    local = roots / "plugins" / "cept"
    cache = roots / ".codex" / "plugins" / "cache" / "eidos-agi" / "cept" / "0.4.1"
    eidos = roots / ".eidos" / "plugins" / "cept"
    local.mkdir(parents=True)
    cache.mkdir(parents=True)
    eidos.mkdir(parents=True)
    for path in (local, cache):
        (path / ".codex-plugin").mkdir()
        (path / ".codex-plugin" / "plugin.json").write_text('{"name":"cept"}', encoding="utf-8")
    (eidos / "plugin.yaml").write_text("slug: cept\nalias: cept\n", encoding="utf-8")

    scan = cleanup_scan((local.parent, roots / ".codex" / "plugins" / "cache" / "eidos-agi", eidos.parent))
    plan = render_cleanup_plan(scan)

    assert "cleanup-cept-sync-derived-copies" in plan
    assert "Agentic instruction:" in plan
    assert "repair the canonical source before syncing derived copies outward" in plan
    assert f"canonical source: {local.resolve()}" in plan
    assert "copy status:" in plan
    assert "suggested commands:" in plan
    assert "rsync -a --delete" in plan
    assert "eidos plugin install" in plan

    payload = render_cleanup_plan(scan, as_json=True)
    assert '"agentic_instruction"' in payload


def _write_mcp_server(path: Path, tool_names: tuple[str, ...]) -> None:
    tools_json = ", ".join(
        f'{{"name": "{name}", "description": "{name}", "inputSchema": {{"type": "object", "properties": {{}}}}}}'
        for name in tool_names
    )
    path.write_text(
        f"""#!/usr/bin/env python3
from __future__ import annotations

import json
import sys

for line in sys.stdin:
    if not line.strip():
        continue
    msg = json.loads(line)
    if msg.get("method") == "initialize":
        print(json.dumps({{"jsonrpc": "2.0", "id": msg.get("id"), "result": {{"protocolVersion": "2024-11-05", "capabilities": {{}}, "serverInfo": {{"name": "test", "version": "0.1.0"}}}}}}), flush=True)
    if msg.get("method") == "tools/list":
        print(json.dumps({{"jsonrpc": "2.0", "id": msg.get("id"), "result": {{"tools": [{tools_json}]}}}}), flush=True)
""",
        encoding="utf-8",
    )
    path.chmod(0o755)


def test_plugin_doctor_fails_when_skill_references_unavailable_mcp_tool(tmp_path):
    plugin_root = tmp_path / "broken-plugin"
    (plugin_root / "skills" / "use-broken").mkdir(parents=True)
    (plugin_root / ".codex-plugin").mkdir()
    (plugin_root / "README.md").write_text("# Broken\n", encoding="utf-8")
    (plugin_root / "LICENSE").write_text("MIT\n", encoding="utf-8")
    (plugin_root / ".codex-plugin" / "plugin.json").write_text(
        '{"name":"broken","description":"Broken plugin."}',
        encoding="utf-8",
    )
    server = plugin_root / "mcp_server.py"
    _write_mcp_server(server, ("broken_delegate",))
    (plugin_root / ".mcp.json").write_text(
        json.dumps({"mcpServers": {"broken": {"command": "python3", "args": [str(server)]}}}),
        encoding="utf-8",
    )
    (plugin_root / "skills" / "use-broken" / "SKILL.md").write_text(
        "Use `broken_delegate`, then use `broken_collect` to inspect diffs.\n",
        encoding="utf-8",
    )

    report = plugin_doctor(plugin_root)

    assert not report.ok
    assert "manifest" in {check.name for check in report.checks if check.ok}
    assert any(check.name == "runtime" and check.ok for check in report.checks)
    assert any(check.name == "agent-discovery" and not check.ok for check in report.checks)
    assert "broken_collect" in "\n".join(report.blockers)


def test_plugin_doctor_passes_manifest_runtime_and_agent_discovery(tmp_path):
    plugin_root = tmp_path / "healthy-plugin"
    (plugin_root / "skills" / "use-healthy").mkdir(parents=True)
    (plugin_root / ".codex-plugin").mkdir()
    (plugin_root / "README.md").write_text("# Healthy\n", encoding="utf-8")
    (plugin_root / "LICENSE").write_text("MIT\n", encoding="utf-8")
    (plugin_root / ".codex-plugin" / "plugin.json").write_text(
        '{"name":"Healthy Plugin","description":"Healthy plugin."}',
        encoding="utf-8",
    )
    server = plugin_root / "mcp_server.py"
    _write_mcp_server(server, ("healthy_delegate", "healthy_collect"))
    (plugin_root / ".mcp.json").write_text(
        json.dumps({"mcpServers": {"healthy": {"command": "python3", "args": [str(server)]}}}),
        encoding="utf-8",
    )
    (plugin_root / "skills" / "use-healthy" / "SKILL.md").write_text(
        "Use `healthy_delegate`, then use `healthy_collect`.\n",
        encoding="utf-8",
    )

    report = plugin_doctor(plugin_root)
    payload = render_plugin_doctor(report, as_json=True)
    text = render_plugin_doctor(report)

    assert report.ok
    assert {check.name for check in report.checks} >= {"manifest", "runtime", "agent-discovery"}
    assert "Agentic instruction:" in text
    assert "doctor PASS/FAIL is evidence to reconcile" in text
    assert '"ok": true' in payload
    assert '"agentic_instruction"' in payload
    assert "healthy_delegate" in payload


# ---------------------------------------------------------------------------
# Subconscious primitive — optional addon for judgment-shaped agents.
# ---------------------------------------------------------------------------


def test_subconscious_criteria_lists_gating_questions():
    text = "\n".join(subconscious_criteria())
    assert "judgment work" in text
    assert "corrections stream" in text
    assert "long-term preferences" in text
    assert "NOT a primitive whose value is determinism" in text


def test_subconscious_primitive_lists_required_ingredients():
    text = "\n".join(subconscious_primitive_ingredients())
    assert "observation store" in text
    assert "scenario-shape vocabulary" in text
    assert "selection function" in text
    assert "terse priority hint" in text
    assert "proposal queue" in text
    assert "off-path operation" in text
    assert "camouflage discipline" in text


def test_assess_subconscious_fit_recommends_judgment_agents():
    for name in ("leinad", "scry", "reeves", "kai"):
        result = assess_subconscious_fit(name)
        assert result.recommendation == "fit", f"{name} should fit but got {result.recommendation}"


def test_assess_subconscious_fit_skips_deterministic_agents():
    for name in ("knox", "capcom", "dewey"):
        result = assess_subconscious_fit(name)
        assert result.recommendation == "skip", f"{name} should skip but got {result.recommendation}"


def test_assess_subconscious_fit_marks_unknown_for_interview():
    result = assess_subconscious_fit("totally-new-agent")
    assert result.recommendation == "evaluate"
    assert "interview" in result.reasoning.lower() or "registry" in result.reasoning.lower()


def test_render_subconscious_criteria_says_optional_not_standard():
    text = render_subconscious_criteria()
    assert "optional primitive" in text
    assert "not a Felix standard" in text
    assert "second proven instance" in text


def test_render_subconscious_template_references_leinad_and_storage():
    text = render_subconscious_template()
    assert "leinad" in text
    assert "subconscious" in text
    assert "observations.jsonl" in text or "observation store" in text


def test_render_subconscious_assessment_one_agent():
    text = render_subconscious_assessment("knox")
    assert "knox" in text
    assert "SKIP" in text
    assert "deterministic" in text


def test_render_subconscious_assessment_all_agents_when_no_name():
    text = render_subconscious_assessment(None)
    assert "leinad" in text
    assert "knox" in text
    assert "ADOPT" in text
    assert "SKIP" in text


def test_roadmap_now_mentions_subconscious_primitive():
    text = roadmap()
    assert "subconscious" in text.lower()
    assert "judgment-shaped" in text or "judgment shaped" in text
    assert "leinad" in text
    assert "second proven" in text


def test_scaffold_plan_includes_subconscious_recommendation():
    knox_plan = scaffold_plan("knox")
    leinad_plan = scaffold_plan("leinad")

    assert "subconscious primitive" in knox_plan
    assert "do not adopt" in knox_plan

    assert "subconscious primitive" in leinad_plan
    assert "consider adopting" in leinad_plan


def test_render_agent_template_lists_subconscious_as_optional_addon():
    text = render_agent_template()
    assert "Optional add-ons" in text
    assert "subconscious primitive" in text
    assert "NOT in the default template" in text


def test_subconscious_is_not_in_universal_standards():
    """Subconscious must remain optional, never enter STANDARD_AGENT_REQUIREMENTS."""
    text = "\n".join(standards())
    assert "subconscious" not in text.lower(), (
        "subconscious accidentally landed in universal standards; it must stay optional"
    )
