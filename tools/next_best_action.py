#!/usr/bin/env python3
"""Print the single highest-value next action for a packet.

Uses labor_estimates.estimate_remaining() to find stages still needing work,
sorts by estimated remaining minutes, and prints only the top recommended
command. If no stages remain, points to the human OAuth step.
Soft only; no invented content, no writes, no API, no secrets.
Reduces "what should I do next" decision labor across future packets by
collapsing multi-stage inspection into one prioritized command.
Complements unified_full_check.py and unified_labor_action_plan.py.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from labor_estimates import estimate_remaining, recommended_command


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Single highest-value next action for a packet (soft; no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("NEXT BEST ACTION (single highest remaining-minutes stage)")
    print(f"Packet: {packet}")
    print("Soft only; no invent, no write, no secrets, no dispatch.")
    print("=" * 60)
    print()

    remaining = estimate_remaining(packet)
    if not remaining:
        print("No remaining soft stages detected for this packet.")
        print()
        print("## RECOMMENDED NEXT")
        print("- Local artifacts appear present. Prefer the human OAuth step to publish:")
        print("  python3 tools/oauth_complete_guide.py")
        print("  or docs/HUMAN_PRIORITY.md then three secrets + single execute=true dispatch.")
        print()
        print("Do not invent media or analytics. Primary gate remains STALL_OAUTH_IDLE until secrets are set.")
        return 0

    # Top item is already sorted highest minutes first
    key, mins, label, tool = remaining[0]
    cmd = recommended_command(key, tool, packet)

    print(f"## TOP STAGE")
    print(f"- {label} (~{mins:.1f} min remaining)")
    print()
    print("## RECOMMENDED NEXT (single command)")
    print(f"- {cmd}")
    print()
    if len(remaining) > 1:
        print("## OTHER REMAINING (lower priority)")
        for k, m, lab, t in remaining[1:4]:
            print(f"- {lab} (~{m:.1f} min)")
        if len(remaining) > 4:
            print(f"- ... and {len(remaining) - 4} more")
        print()
    print("Run the command above, then re-run this tool. Soft estimates only.")
    print("Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
