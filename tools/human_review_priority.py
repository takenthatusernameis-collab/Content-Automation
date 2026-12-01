#!/usr/bin/env python3
"""Estimate remaining human review minutes per stage for a packet and prioritize.

Uses the shared labor_estimates.py module (labor map midpoints + file presence).
Prints a prioritized list (highest remaining minutes first) so a human knows which
stages still need attention.

Does not invent content, rewrite files, or call YouTube. Soft estimates only.
Hard gates remain elsewhere. Reduces decision overhead on what to review next.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from labor_estimates import estimate_remaining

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
    print("=" * 70)
    print()

    prioritized = estimate_remaining(packet)
    # Drop the tool name for the simpler printer (it only needs minutes + label)
    total = sum(r for _, r, _, _ in prioritized)
    print(f"Estimated total remaining human review minutes: ~{total:.1f}")
    print()
    print("Prioritized stages (highest remaining first):")
    for i, (key, mins, label, _tool) in enumerate(prioritized, 1):
        if mins > 0.1:
            print(f"  {i:2d}. {label:40s} ~{mins:4.1f} min")
    print()
    print("Focus human time on the top items. After review, re-run this or the suite.")
    print("Once OAuth secrets are set and a video id exists, remaining minutes drop further.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
