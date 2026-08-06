import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_plugin_manifest_and_self_improvement_boundary():
    manifest = json.loads((ROOT / ".codex-plugin/plugin.json").read_text())
    skill = (ROOT / "skills/self-improve-felix/SKILL.md").read_text()

    assert manifest["name"] == "felix"
    assert manifest["skills"] == "./skills/"
    assert "Do not open the URL, create an issue, post telemetry" in skill
    assert "Felix suggestion (not sent)" in skill
