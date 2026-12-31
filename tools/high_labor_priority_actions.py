#!/usr/bin/env python3
"""Soft ranked priority list focused on the highest recurring labor stages.

Inspects presence signals for the four highest-labor stages from the labor map
(script ~12 min, narration ~15 min, assembly ~7.5 min, research ~6 min) and
ranks incomplete ones by midpoint minutes, recommending the matching
priority-action tool.

Soft only: no invented content or media; no writes; no generation; no API.
Reduces sequential "which expensive stage next?" decision labor by collapsing
the top recurring costs into one focused package (compounding for every future
packet). Complements packet_priority_actions.py (all stages) and
packet_labor_estimate.py (minutes ranking). Primary remaining gate remains
OAuth secrets while STALL_OAUTH_IDLE.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Soft midpoints from labor_reduction_map.md (do not invent new numbers).
STAGE_MINUTES = {
    "narration": 15.0,
    "script": 12.0,
    "assembly": 7.5,
    "research": 6.0,
}

STAGE_TOOLS = {
    "narration": "python3 tools/narration_priority_actions.py",
    "script": "python3 tools/script_priority_actions.py",
    "assembly": "python3 tools/assembly_priority_actions.py",
    "research": "python3 tools/research_priority_actions.py",
}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft ranked actions for the highest recurring labor stages (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    def has(name: str) -> bool:
        return (packet / name).is_file()

    def has_dir(name: str) -> bool:
        p = packet / name
        return p.is_dir() and any(p.iterdir())

    incomplete: list[tuple[float, str, str]] = []

    if not has("script.md") and not has("draft.md"):
        incomplete.append((STAGE_MINUTES["script"], "script", "script.md / draft.md missing"))
    if not has("claims.md") and not has("research.md"):
        incomplete.append((STAGE_MINUTES["research"], "research", "research/claims missing"))
    if not has_dir("vo"):
        incomplete.append((STAGE_MINUTES["narration"], "narration", "Selected VO directory empty or missing"))
    if not has("export/master.mp4") and not (packet / "export" / "master.mp4").is_file():
        incomplete.append((STAGE_MINUTES["assembly"], "assembly", "export/master not confirmed"))

    incomplete.sort(key=lambda x: -x[0])

    print("HIGH-LABOR PRIORITY ACTIONS (soft ranked; top recurring stages only)")
    print(f"Packet: {packet}")
    print("Focuses on script / narration / assembly / research (highest recurring minutes).")
    print("Soft midpoints from labor_reduction_map.md only. No invented content.")
    print("=" * 76)
    print()

    if not incomplete:
        print("- No incomplete signals among the four highest-labor stages.")
        print(f"  next: python3 tools/packet_priority_actions.py {packet}")
        print(f"  or: python3 tools/packet_labor_estimate.py {packet}")
    else:
        print("## RANKED INCOMPLETE HIGH-LABOR STAGES (highest minutes first)")
        for i, (mins, stage, reason) in enumerate(incomplete, 1):
            tool = STAGE_TOOLS.get(stage, "python3 tools/packet_priority_actions.py")
            print(f"{i}. {stage} (~{mins:.1f} min) — {reason}")
            print(f"   next: {tool} {packet}")
        print()
        print(f"Approximate remaining high-labor minutes: ~{sum(m for m, _, _ in incomplete):.1f}")

    print()
    print("## NOTES")
    print("- Soft estimates only. Actual time varies.")
    print("- Use the individual *_priority_actions.py tools for detailed next commands.")
    print(f"- Full packet view: python3 tools/packet_labor_estimate.py {packet}")
    print("- Primary remaining human gate: python3 tools/oauth_complete_guide.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
