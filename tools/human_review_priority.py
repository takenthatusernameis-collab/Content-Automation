#!/usr/bin/env python3
"""Estimate remaining human review minutes per stage for a packet and prioritize.

Uses the shared labor_estimates.py module (labor map midpoints + file presence).
Prints a prioritized list (highest remaining minutes first) so a human knows which
stages still need attention.

Now also prints copy-paste recommended next commands for the top remaining stages
(using the associated spotcheck tool, plus script_labor_action_plan.py when script
stages dominate). Soft estimates only. Reduces decision and tool-switching overhead.

Does not invent content, rewrite files, or call YouTube. Hard gates remain elsewhere.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from labor_estimates import estimate_remaining

def recommended_for(key: str, tool: str, packet: Path) -> str:
    """Return a copy-paste command suggestion for a stage key."""
    p = str(packet)
    if key in ("script_draft", "script_expand"):
        return f"python3 tools/script_labor_action_plan.py {p}   # or {tool}"
    return f"python3 tools/{tool} {p}"

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prioritize remaining human review minutes for a packet (estimates only)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}")
        return 1

    print("HUMAN REVIEW PRIORITY ESTIMATOR (soft estimates from labor map + file presence)")
    print(f"Packet: {packet}")
    print("These are approximate remaining minutes. Run spotcheck_suite.py for structured flags.")
    print("Hard gates remain in individual scanners. Do not invent content.")
    print("Primary remaining gate is still the human OAuth step (STALL_OAUTH_IDLE).")
    print("=" * 70)
    print()

    prioritized = estimate_remaining(packet)
    total = sum(r for _, r, _, _ in prioritized)
    print(f"Estimated total remaining human review minutes: ~{total:.1f}")
    print()
    print("Prioritized stages (highest remaining first):")
    shown = []
    for i, (key, mins, label, tool) in enumerate(prioritized, 1):
        if mins > 0.1:
            print(f"  {i:2d}. {label:40s} ~{mins:4.1f} min")
            shown.append((key, mins, label, tool))
    print()

    # Recommended next for top stages
    if shown:
        print("## RECOMMENDED NEXT (top stages; copy-paste ready; soft only)")
        for key, mins, label, tool in shown[:3]:
            cmd = recommended_for(key, tool, packet)
            print(f"- {label} (~{mins:.1f} min): {cmd}")
        print()
        print("For full multi-stage flags: python3 tools/spotcheck_suite.py " + str(packet))
    print()
    print("Focus human time on the top items. After review, re-run this or the suite.")
    print("Once OAuth secrets are set and a video id exists, remaining minutes drop further.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
