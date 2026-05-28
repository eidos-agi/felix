from __future__ import annotations

import json
import re
from pathlib import Path

from felix import cli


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


def _write_healthy_plugin(root: Path) -> None:
    (root / "skills" / "use-healthy").mkdir(parents=True)
    (root / ".codex-plugin").mkdir()
    (root / "README.md").write_text("# Healthy\n", encoding="utf-8")
    (root / "LICENSE").write_text("MIT\n", encoding="utf-8")
    (root / ".codex-plugin" / "plugin.json").write_text(
        '{"name":"Healthy Plugin","description":"Healthy plugin."}',
        encoding="utf-8",
    )
    server = root / "mcp_server.py"
    _write_mcp_server(server, ("healthy_delegate",))
    (root / ".mcp.json").write_text(
        json.dumps(
            {"mcpServers": {"healthy": {"command": "python3", "args": [str(server)]}}}
        ),
        encoding="utf-8",
    )
    (root / "skills" / "use-healthy" / "SKILL.md").write_text(
        "# Use Healthy\n\nNo MCP tool references.\n",
        encoding="utf-8",
    )


def test_cli_exposes_plugin_command_group() -> None:
    parser = cli.build_parser()

    help_text = parser.format_help()
    args = parser.parse_args(["plugin", "doctor", "/tmp/example-plugin"])

    assert "plugin" in help_text
    assert args.command == "plugin"
    assert args.plugin_command == "doctor"


def test_skill_advertised_felix_commands_parse() -> None:
    skill = (
        Path(__file__).resolve().parents[1] / "skills" / "use-felix-cli" / "SKILL.md"
    )
    text = skill.read_text(encoding="utf-8")
    parser = cli.build_parser()

    examples = [
        line.strip()
        for line in text.splitlines()
        if line.strip().startswith("felix ")
        and not line.strip().startswith("felix-of-felix ")
    ]

    assert examples
    for example in examples:
        argv = _example_to_argv(example)
        try:
            parser.parse_args(argv)
        except SystemExit as exc:
            assert exc.code == 0


def test_skill_and_install_docs_are_machine_portable() -> None:
    root = Path(__file__).resolve().parents[1]
    paths = [
        root / "skills" / "use-felix-cli" / "SKILL.md",
        root / "CODEX-PLUGIN.md",
    ]
    text = "\n".join(path.read_text(encoding="utf-8") for path in paths)

    assert "/Users/dshanklinbv" not in text
    assert "$HOME/repos-eidos-agi/felix" in text


def _example_to_argv(example: str) -> list[str]:
    normalized = re.sub(r"<[^>]+>", "example", example)
    normalized = normalized.replace('"', "")
    parts = normalized.split()
    assert parts[0] == "felix"
    return parts[1:]


def test_cli_plugin_doctor_runs_from_installed_surface(tmp_path: Path, capsys) -> None:
    plugin_root = tmp_path / "healthy-plugin"
    _write_healthy_plugin(plugin_root)

    rc = cli.main(["plugin", "doctor", str(plugin_root), "--json"])

    assert rc == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["ok"] is True
    assert payload["name"] == "healthy-plugin"
