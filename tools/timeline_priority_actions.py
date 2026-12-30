#!/usr/bin/env python3
"""Prioritized Timeline-stage action list that aggregates soft signals.

Runs timeline.py --dry-run (or presence checks) to surface ready_to_assemble, VO,
cards mapping, spoken/export estimates, plan presence, and soft flags.
Outputs a ranked list of the top 3–5 highest-leverage next actions with the exact
tool command to run.

Soft only: no invented cut lists, timings, or media, no writes, no ffmpeg, no API,
no secrets. Reduces decision labor on the Timeline / assembly planning stage (1–3 min)
that improves cut accuracy and export readiness by collapsing multiple sequential
checks into one prioritized package.
Complements timeline_one_stop_guide.py, timeline_labor_action_plan.py, and
timeline_spotcheck_assistant.py.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prioritized soft action list for the Timeline / assembly planning stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    has_timeline = (packet / "timeline.md").is_file() or (packet / "assembly_plan.md").is_file()
    has_script = (packet / "script.md").is_file()

    print("TIMELINE PRIORITY ACTIONS (soft ranked list; no invented cuts or timings)")
    print(f"Packet: {packet}")
    print("Aggregates dry-run status (ready_to_assemble, VO, cards, estimates), plan presence, and soft flags.")
    print("Reduces sequential check + decision labor on the Timeline stage that improves cut accuracy and export readiness.")
    print("=" * 76)
    print()

    ready = "unknown"
    vo_on_disk = "unknown"
    cards = "unknown"
    spoken = "unknown"
    export = "unknown"
    clock = "unknown"
    flags: list[str] = []

    if has_script:
        cmd = [sys.executable, str(TOOLS / "timeline.py"), str(packet), "--dry-run"]
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=60,
                cwd=str(ROOT),
            )
            output = result.stdout + (result.stderr or "")
            for line in output.splitlines():
                line_s = line.strip()
                line_l = line_s.lower()
                if line_l.startswith("ready_to_assemble:"):
                    ready = line.split(":", 1)[1].strip()
                elif line_l.startswith("vo_on_disk:"):
                    vo_on_disk = line.split(":", 1)[1].strip()
                elif line_l.startswith("cards:"):
                    cards = line.split(":", 1)[1].strip()
                elif line_l.startswith("spoken:"):
                    spoken = line.split(":", 1)[1].strip()
                elif line_l.startswith("export:"):
                    export = line.split(":", 1)[1].strip()
                elif line_l.startswith("clock:"):
                    clock = line.split(":", 1)[1].strip()
        except Exception as e:
            flags.append("timeline_run_failed")
            print(f"- timeline.py dry-run failed: {e}")
    else:
        flags.append("missing_script")

    if not has_timeline:
        flags.append("missing_plan")
    if ready != "yes":
        flags.append("not_ready_to_assemble")
    if vo_on_disk != "yes":
        flags.append("vo_missing")
    if "/" in cards:
        try:
            ready_c, planned_c = cards.split("/", 1)
            if ready_c.strip() != planned_c.strip() and planned_c.strip() not in ("0", ""):
                flags.append("cards_incomplete")
        except ValueError:
            flags.append("cards_unparseable")

    actions: list[tuple[int, str, str]] = []  # (priority, description, tool)

    if "missing_script" in flags:
        actions.append((100, "script.md missing — create or apply script before timeline planning", "python3 tools/script_one_stop_guide.py"))
    if "timeline_run_failed" in flags:
        actions.append((95, "timeline.py dry-run failed — ensure tools are runnable and script present", "python3 tools/timeline.py"))
    if "vo_missing" in flags:
        actions.append((90, "Selected VO not on disk — place take or generate authorized fallback", "python3 tools/narration_priority_actions.py"))
    if "cards_incomplete" in flags or "cards_unparseable" in flags:
        actions.append((80, "Cards incomplete or unparseable — generate or confirm per assets.md", "python3 tools/cards_priority_actions.py"))
    if "not_ready_to_assemble" in flags and "vo_missing" not in flags and "cards_incomplete" not in flags:
        actions.append((75, "ready_to_assemble=no — resolve remaining blockers before encode planning", "python3 tools/timeline_one_stop_guide.py"))
    if "missing_plan" in flags:
        actions.append((60, "timeline.md or assembly_plan.md missing — review dry-run then write if desired", "python3 tools/timeline.py"))

    if not flags or (len(flags) == 1 and flags[0] == "missing_plan" and ready == "yes"):
        actions.append((40, "Signals look clear; review plan continuity then proceed to assembly", "python3 tools/assembly_priority_actions.py"))
        actions.append((30, "Timeline solid; start assembly one-stop", "python3 tools/assembly_one_stop_guide.py"))

    if not any(a[0] >= 50 for a in actions):
        actions.append((20, "Technical signals clear; focus on human sensory review of cut continuity", "python3 tools/timeline_spotcheck_assistant.py"))
        actions.append((10, "Confirm human approval of plan then proceed to assembly", "python3 tools/assembly_priority_actions.py"))

    # Sort by priority descending, take top 5
    actions.sort(key=lambda x: -x[0])
    top = actions[:5]

    print("## TOP PRIORITY ACTIONS (highest leverage first)")
    if not top:
        print("- No major soft flags. Focus on human confirmation of cut list quality and continuity.")
        print(f"  next: python3 tools/timeline_one_stop_guide.py {packet}")
    else:
        for i, (_, desc_text, tool) in enumerate(top, 1):
            print(f"{i}. {desc_text}")
            print(f"   next: {tool} {packet}")
    print()

    print("## RECOMMENDED FULL PATH")
    print(f"- one-stop starter: python3 tools/timeline_one_stop_guide.py {packet}")
    print(f"- labor plan: python3 tools/timeline_labor_action_plan.py {packet}")
    print(f"- spotcheck: python3 tools/timeline_spotcheck_assistant.py {packet}")
    print(f"- dry-run: python3 tools/timeline.py {packet} --dry-run")
    print(f"- then assembly: python3 tools/assembly_priority_actions.py {packet}")
    print()
    print("Soft only. Do not invent cuts or timings. Primary remaining human gate remains OAuth secrets while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
