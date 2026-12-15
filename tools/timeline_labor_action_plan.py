#!/usr/bin/env python3
"""Print a prioritized action plan for the timeline / assembly planning stage.

Runs the existing timeline.py --dry-run and surfaces ready_to_assemble, VO presence,
cards mapping, spoken/export estimates as a prioritized soft action plan with concrete
actions and recommended next commands.
So a human can address timeline readiness faster than reading the full markdown or
spotcheck list alone.
Hard planning remains in timeline.py. Does not invent media, write files, or run ffmpeg.
Reduces recurring timeline / assembly planning review minutes across future videos.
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
        description="Prioritized soft action plan for timeline / assembly planning stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("TIMELINE LABOR ACTION PLAN (soft prioritized flags + actions; timeline / assembly planning stage)")
    print(f"Packet: {packet}")
    print("Sources: timeline.py --dry-run key status (ready_to_assemble, VO, cards, estimates).")
    print("Soft only; no invent, no write. Hard planning remains in timeline.py. Never writes timeline.md or runs ffmpeg.")
    print("Do not invent media or treat a report as a pass.")
    print("=" * 76)
    print()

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
    except Exception as e:
        print(f"Failed to run timeline.py: {e}")
        print("Soft flags: timeline_run_failed")
        print("Action: ensure script.md exists and timeline.py is runnable.")
        return 1

    ready = "unknown"
    vo_on_disk = "unknown"
    cards = "unknown"
    spoken = "unknown"
    export = "unknown"
    clock = "unknown"
    packet_name = packet.name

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
        elif line_l.startswith("packet:"):
            packet_name = line.split(":", 1)[1].strip()

    print(f"Packet: {packet_name}")
    print(f"Ready to assemble: {ready}")
    print(f"VO on disk: {vo_on_disk}")
    print(f"Cards: {cards}")
    print(f"Spoken estimate: {spoken}")
    print(f"Export estimate: {export}")
    print(f"Clock: {clock}")
    print()

    flags = []
    priority_items = []

    if ready != "yes":
        flags.append("not_ready_to_assemble")
        priority_items.append((3, "not_ready_to_assemble", "Timeline reports ready_to_assemble=no"))
    if vo_on_disk != "yes":
        flags.append("vo_missing")
        priority_items.append((3, "vo_missing", "Selected VO not on disk"))
    if "/" in cards:
        try:
            ready_c, planned_c = cards.split("/", 1)
            ready_n = int(ready_c.strip())
            planned_n = int(planned_c.strip())
            if planned_n > 0 and ready_n != planned_n:
                flags.append("cards_incomplete")
                priority_items.append((2, "cards_incomplete", f"Cards on disk {ready_n}/{planned_n}"))
            elif planned_n == 0:
                flags.append("no_cards_planned")
                priority_items.append((2, "no_cards_planned", "No cards planned"))
        except ValueError:
            flags.append("cards_unparseable")
            priority_items.append((1, "cards_unparseable", "Cards status unparseable"))

    if "missing script" in output.lower() or "missing script.md" in output.lower():
        flags.append("missing_script")
        priority_items.append((3, "missing_script", "script.md missing"))

    flag_str = ", ".join(flags) if flags else "none"
    print(f"Soft flags: {flag_str}")
    print()

    print("## PRIORITIZED ACTIONS (highest priority first; soft only)")
    if priority_items:
        priority_items.sort(key=lambda x: -x[0])
        for prio, kind, desc in priority_items[:6]:
            print(f"- {desc}")
            if kind == "vo_missing":
                print("  Action: place Selected VO on the DROP path (vo/<packet>-take-selected.wav) or generate via narration_adapter if authorized.")
            elif kind == "cards_incomplete":
                print("  Action: generate missing card PNGs via card_generator.py (do not commit) or confirm assets.md mappings.")
            elif kind == "not_ready_to_assemble":
                print("  Action: resolve VO and cards so ready_to_assemble=yes before encode planning.")
            elif kind == "missing_script":
                print("  Action: ensure script.md exists with spoken sections for timeline planning.")
            elif kind == "no_cards_planned":
                print("  Action: review assets.md for card mappings or run card_generator.")
            else:
                print("  Action: review timeline.py dry-run output and address the flagged item.")
    else:
        print("- No strong soft flags. Timeline reports ready. Focus on human confirmation of cut list.")
    print()

    print("## RECOMMENDED NEXT (copy-paste ready)")
    p = str(packet)
    print(f"- structured list: python3 tools/timeline_spotcheck_assistant.py {p}")
    print(f"- full dry-run: python3 tools/timeline.py {p} --dry-run")
    print(f"- write timeline.md (if desired): python3 tools/timeline.py {p} --write")
    print()
    print("These targets reduce free-form timeline inspection time. Prefer concrete actions.")
    print("Soft only; human still verifies. Hard planning remains in timeline.py. Prefer the human OAuth step for publish once local gates pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
