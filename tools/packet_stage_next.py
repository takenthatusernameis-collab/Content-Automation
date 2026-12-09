#!/usr/bin/env python3
"""Print the single highest-leverage next soft tool for any packet stage.

Uses the shared labor_estimates module (map midpoints + file presence bonuses)
to identify the stage with the largest remaining human minutes, then prints
exactly one copy-paste recommended command for that stage.

Special-cases the highest-labor script stages via the existing recommended_command
(which routes them to script_stage_next.py). Soft informational only.
Does not invent content, rewrite files, or call YouTube.

Reduces recurring human minutes across every stage by eliminating "which tool
next" decision time for the current highest-labor item. Compounds across every
future packet. Complements human_review_priority.py and the stage-specific coaches.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from labor_estimates import estimate_remaining, recommended_command

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Single recommended next soft tool for the highest remaining labor stage on a packet (no invent)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    prioritized = estimate_remaining(packet)
    top = None
    for key, mins, label, tool in prioritized:
        if mins > 0.1:
            top = (key, mins, label, tool)
            break

    print("PACKET STAGE NEXT (single recommended soft tool; highest remaining labor)")
    print(f"Packet: {packet}")
    if not top:
        print("No stages with remaining minutes above threshold.")
        print("Recommended: python3 tools/spotcheck_suite.py " + str(packet))
        print("Primary remaining gate is still the human OAuth step (STALL_OAUTH_IDLE).")
        return 0

    key, mins, label, tool = top
    cmd = recommended_command(key, tool, packet)
    print(f"Top stage: {label} (~{mins:.1f} min remaining)")
    print()
    print("## RECOMMENDED NEXT (copy-paste)")
    print(cmd)
    print(f"Reason: highest remaining human minutes on the labor map for this packet.")
    print()
    print("Soft estimates only. Hard gates remain elsewhere. No invent, no write.")
    print("For full prioritized list: python3 tools/human_review_priority.py " + str(packet))
    print("Prefer the human OAuth step for publish once local gates pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
