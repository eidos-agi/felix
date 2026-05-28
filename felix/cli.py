from __future__ import annotations

import argparse
from pathlib import Path

from .core import (
    agentic_context_source,
    audit_brand_safety,
    cleanup_apply,
    cleanup_scan,
    doctor,
    fetch_agentic_context,
    find_agent,
    list_agents,
    plugin_doctor,
    plugin_distribution_plan,
    render_agent_interview,
    render_agent_template,
    render_brand_safety,
    render_cleanup_plan,
    render_cleanup_scan,
    render_plugin_doctor,
    render_plugin_distribution_plan,
    render_scaffold_result,
    render_self_checks,
    render_subconscious_assessment,
    render_subconscious_criteria,
    render_subconscious_template,
    roadmap,
    run_checks,
    scaffold,
    scaffold_plan,
    standards,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="felix",
        description="Felix: build and maintain agent ecosystems.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("doctor", help="check local prerequisites")
    subparsers.add_parser("check", help="run Felix's local maintenance checks")
    subparsers.add_parser("roadmap", help="show Felix's agent-building roadmap")
    subparsers.add_parser("self", help="audit Felix against his own standards")
    subparsers.add_parser(
        "standards", help="show standard requirements for every agent"
    )
    subparsers.add_parser(
        "agentic-context", help="fetch the latest agentic intelligence context gist"
    )
    subparsers.add_parser(
        "agentic-context-source", help="show the live agentic intelligence context URL"
    )
    subparsers.add_parser(
        "agent-template", help="show the reusable Python agent CLI template"
    )
    brand_parser = subparsers.add_parser(
        "brand-safety", help="audit protected brand references"
    )
    brand_parser.add_argument(
        "--root", type=Path, help="root to scan; defaults to this repo"
    )
    interview_parser = subparsers.add_parser(
        "interview", help="run the pre-scaffold role-boundary interview"
    )
    interview_parser.add_argument("name")
    interview_parser.add_argument(
        "--purpose", default="", help="brief purpose to improve overlap checks"
    )

    agents_parser = subparsers.add_parser("agents", help="inspect known agents")
    agents_sub = agents_parser.add_subparsers(dest="agents_command", required=True)
    agents_sub.add_parser("list", help="list known agents")
    show_parser = agents_sub.add_parser("show", help="show one known agent")
    show_parser.add_argument("name")

    plugin_parser = subparsers.add_parser(
        "plugin", help="plan plugin distribution through Felix standards"
    )
    plugin_sub = plugin_parser.add_subparsers(dest="plugin_command", required=True)
    plugin_plan_parser = plugin_sub.add_parser(
        "plan", help="draft an Eidos marketplace and website distribution plan"
    )
    plugin_plan_parser.add_argument(
        "source", type=Path, help="local Codex/Claude plugin or source repo"
    )
    plugin_plan_parser.add_argument(
        "--target",
        default="eidos-marketplace",
        help="distribution target; default: eidos-marketplace",
    )
    plugin_plan_parser.add_argument(
        "--json", action="store_true", help="emit JSON instead of Markdown"
    )
    plugin_doctor_parser = plugin_sub.add_parser(
        "doctor", help="check manifest, runtime, and agent-discovery plugin health"
    )
    plugin_doctor_parser.add_argument(
        "source", type=Path, help="local Codex/Claude plugin or source repo"
    )
    plugin_doctor_parser.add_argument(
        "--json", action="store_true", help="emit JSON instead of Markdown"
    )

    scaffold_parser = subparsers.add_parser(
        "scaffold-plan", help="show the planned scaffold for an agent"
    )
    scaffold_parser.add_argument("name")

    subconscious_parser = subparsers.add_parser(
        "subconscious",
        help="optional primitive for judgment-shaped agents — gating, template, per-agent fit",
    )
    subconscious_sub = subconscious_parser.add_subparsers(
        dest="subconscious_command", required=True
    )
    subconscious_sub.add_parser(
        "criteria", help="show gating criteria for adopting the subconscious primitive"
    )
    subconscious_sub.add_parser(
        "template", help="show the minimum ingredients of the subconscious primitive"
    )
    assess_parser = subconscious_sub.add_parser(
        "assess",
        help="recommend whether an agent should adopt the subconscious; omit name to assess all known agents",
    )
    assess_parser.add_argument(
        "name", nargs="?", help="agent name; omit to assess all known agents"
    )

    scaffold_write_parser = subparsers.add_parser(
        "scaffold", help="dry-run or write a starter agent repo"
    )
    scaffold_write_parser.add_argument("name")
    scaffold_write_parser.add_argument(
        "--root", type=Path, help="target repo root; defaults to ./<name>"
    )
    scaffold_write_parser.add_argument(
        "--write", action="store_true", help="write files; default is dry-run"
    )
    scaffold_write_parser.add_argument(
        "--force", action="store_true", help="overwrite existing files when writing"
    )

    cleanup_parser = subparsers.add_parser(
        "cleanup", help="scan, plan, and safely apply plugin/software duplicate cleanup"
    )
    cleanup_sub = cleanup_parser.add_subparsers(dest="cleanup_command", required=True)
    cleanup_scan_parser = cleanup_sub.add_parser(
        "scan", help="inventory plugin copies and cleanup items"
    )
    cleanup_scan_parser.add_argument(
        "--json", action="store_true", help="emit JSON instead of text"
    )
    cleanup_plan_parser = cleanup_sub.add_parser(
        "plan", help="emit prioritized cleanup docket"
    )
    cleanup_plan_parser.add_argument(
        "--json", action="store_true", help="emit JSON instead of text"
    )
    cleanup_apply_parser = cleanup_sub.add_parser(
        "apply", help="apply one safe cleanup item"
    )
    cleanup_apply_parser.add_argument("item_id")
    cleanup_apply_parser.add_argument(
        "--confirm", action="store_true", help="required to mutate the filesystem"
    )
    cleanup_apply_parser.add_argument(
        "--json", action="store_true", help="emit JSON instead of text"
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "doctor":
        print("\n".join(doctor()))
        return 0

    if args.command == "check":
        return run_checks()

    if args.command == "roadmap":
        print(roadmap())
        return 0

    if args.command == "self":
        print(render_self_checks())
        return 0

    if args.command == "standards":
        for item in standards():
            print(f"- {item}")
        return 0

    if args.command == "agentic-context":
        print(fetch_agentic_context())
        return 0

    if args.command == "agentic-context-source":
        print(agentic_context_source())
        return 0

    if args.command == "agent-template":
        print(render_agent_template())
        return 0

    if args.command == "brand-safety":
        print(render_brand_safety(args.root))
        return 1 if audit_brand_safety(args.root) else 0

    if args.command == "interview":
        print(render_agent_interview(args.name, purpose=args.purpose))
        return 0

    if args.command == "agents":
        if args.agents_command == "list":
            for agent in list_agents():
                print(f"{agent.name}\t{agent.status}\t{agent.role}")
            return 0
        if args.agents_command == "show":
            try:
                agent = find_agent(args.name)
            except KeyError as exc:
                parser.error(str(exc))
            print(f"name: {agent.name}")
            print(f"role: {agent.role}")
            print(f"repo: {agent.repo}")
            print(f"status: {agent.status}")
            print(f"next: {agent.next_action}")
            return 0

    if args.command == "plugin":
        if args.plugin_command == "plan":
            try:
                plan = plugin_distribution_plan(args.source, target=args.target)
            except ValueError as exc:
                parser.error(str(exc))
            print(render_plugin_distribution_plan(plan, as_json=args.json))
            return 0
        if args.plugin_command == "doctor":
            report = plugin_doctor(args.source)
            print(render_plugin_doctor(report, as_json=args.json))
            return 0 if report.ok else 1

    if args.command == "subconscious":
        if args.subconscious_command == "criteria":
            print(render_subconscious_criteria())
            return 0
        if args.subconscious_command == "template":
            print(render_subconscious_template())
            return 0
        if args.subconscious_command == "assess":
            print(render_subconscious_assessment(args.name))
            return 0

    if args.command == "scaffold-plan":
        print(scaffold_plan(args.name))
        return 0

    if args.command == "scaffold":
        result = scaffold(args.name, root=args.root, write=args.write, force=args.force)
        print(render_scaffold_result(result))
        return 1 if result.skipped else 0

    if args.command == "cleanup":
        if args.cleanup_command == "scan":
            print(render_cleanup_scan(cleanup_scan(), as_json=args.json))
            return 0
        if args.cleanup_command == "plan":
            print(render_cleanup_plan(cleanup_scan(), as_json=args.json))
            return 0
        if args.cleanup_command == "apply":
            result = cleanup_apply(args.item_id, confirm=args.confirm)
            if args.json:
                import json

                print(json.dumps(result, indent=2))
            else:
                print(f"Felix cleanup apply: {'PASS' if result.get('ok') else 'FAIL'}")
                for key, value in result.items():
                    print(f"{key}: {value}")
            return 0 if result.get("ok") else 1

    parser.error("unhandled command")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
