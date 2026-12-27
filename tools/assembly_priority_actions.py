#!/usr/bin/env python3
"""Prioritized assembly-stage action list that aggregates soft signals.

Reads selected take under packet vo/, cards presence (assets.md + pngs),
timeline.md / assembly_plan.md presence, and export/master.mp4 header.
Outputs a ranked list of the top 3–5 highest-leverage next actions
with the exact tool command to run.

Soft only: no invented media, no writes, no ffmpeg execute, no API, no secrets.
Reduces decision labor on the assembly stage (0–15 min) by collapsing multiple
sequential checks into one prioritized package.
Complements assembly_one_stop_guide.py, assembly_labor_action_plan.py,
and timeline_one_stop_guide.py.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

MIN_TAKE_BYTES = 1000


def find_selected_take(packet: Path) -> Path | None:
    vo_dir = packet / "vo"
    if not vo_dir.is_dir():
        return None
    for ext in (".wav", ".flac"):
        candidates = list(vo_dir.glob(f"*-take-selected{ext}"))
        if candidates:
            return candidates[0]
    return None


def cards_status(packet: Path) -> tuple[int, int]:
    assets = packet / "assets.md"
    planned = 0
    if assets.is_file():
        text = assets.read_text(encoding="utf-8", errors="replace").lower()
        planned = text.count(".png") or text.count("card")
    cards_dir = packet / "cards"
    present = len(list(packet.glob("*.png")))
    if cards_dir.is_dir():
        present += len(list(cards_dir.glob("*.png")))
    return planned, present


def export_ok(packet: Path) -> bool:
    export = packet / "export" / "master.mp4"
    if not export.is_file() or export.stat().st_size < 1000:
        return False
    try:
        with export.open("rb") as f:
            head = f.read(32)
            return b"ftyp" in head
    except Exception:
        return False


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prioritized soft action list for the assembly / export stage (no invent, no write, no execute)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    take = find_selected_take(packet)
    has_take = take is not None
    take_size = take.stat().st_size if has_take else 0
    planned, present = cards_status(packet)
    has_plan = (packet / "timeline.md").is_file() or (packet / "assembly_plan.md").is_file()
    export_present = export_ok(packet)

    print("ASSEMBLY PRIORITY ACTIONS (soft ranked list; no invented media)")
    print(f"Packet: {packet}")
    print("Aggregates selected-take presence/size, cards signal, timeline plan, and export/master status.")
    print("Reduces sequential check + decision labor on the assembly stage.")
    print("=" * 76)
    print()

    actions: list[tuple[int, str, str]] = []  # (priority, description, tool)

    if not has_take:
        actions.append((100, "Ensure authorized selected take exists in packet vo/*-take-selected.wav (or .flac)", "python3 tools/narration_priority_actions.py"))
    elif take_size < MIN_TAKE_BYTES:
        actions.append((90, f"Selected take is tiny ({take_size} bytes); verify or replace with a real take", "python3 tools/media_qa.py"))

    if present == 0 and planned > 0:
        actions.append((85, f"Cards missing on disk (planned ~{planned}); generate or place per assets.md", "python3 tools/cards_one_stop_guide.py"))
    elif present < planned and planned > 0:
        actions.append((70, f"Cards incomplete (present ~{present} / planned ~{planned})", "python3 tools/cards_labor_action_plan.py"))

    if not has_plan:
        actions.append((60, "Generate or review timeline / assembly plan (dry-run first)", "python3 tools/timeline_one_stop_guide.py"))

    if not export_present:
        actions.append((50, "export/master.mp4 missing or invalid; after media_qa PASS run assemble dry-run then --execute only if gates clear", "python3 tools/assemble.py"))

    if has_take and present > 0 and has_plan and not export_present:
        actions.append((40, "Media + plan present; confirm media_qa then assemble dry-run", "python3 tools/assembly_one_stop_guide.py"))

    # Sort by priority descending, take top 5
    actions.sort(key=lambda x: -x[0])
    top = actions[:5]

    print("## TOP PRIORITY ACTIONS (highest leverage first)")
    if not top:
        print("- No major soft flags. Focus on human confirmation of master quality and export continuity.")
        print(f"  next: python3 tools/assembly_labor_action_plan.py {packet}")
    else:
        for i, (_, desc, tool) in enumerate(top, 1):
            print(f"{i}. {desc}")
            print(f"   next: {tool} {packet}")
    print()

    print("## RECOMMENDED FULL PATH")
    print(f"- one-stop starter: python3 tools/assembly_one_stop_guide.py {packet}")
    print(f"- timeline guide: python3 tools/timeline_one_stop_guide.py {packet}")
    print(f"- labor plan: python3 tools/assembly_labor_action_plan.py {packet}")
    print(f"- dry-run: python3 tools/assemble.py {packet}")
    print()
    print("Soft only. Do not invent media. Primary remaining human gate remains OAuth secrets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
