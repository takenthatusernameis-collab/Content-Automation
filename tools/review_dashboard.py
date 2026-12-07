#!/usr/bin/env python3
"""Single-command human review dashboard for a packet.

Combines remaining-minutes priority estimation (from shared labor_estimates.py)
with suggested next commands for the highest-remaining stages (using shared
recommended_command which routes script stages to script_labor_action_plan.py).
Prints a clean prioritized dashboard so a human sees what to review next
and the exact command to surface soft flags or the action plan for that stage.

Does not invent content, rewrite files, or call YouTube.
Hard gates remain elsewhere. Reduces decision + invocation overhead.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from labor_estimates import estimate_remaining, recommended_command

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prioritized human review dashboard (estimates + suggested commands)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}")
        return 1

    print("HUMAN REVIEW DASHBOARD (priority estimates + suggested commands)")
    print(f"Packet: {packet}")
    print("Estimates are soft (labor map midpoints + file presence). Run suggested tools for soft flags or action plans.")
    print("Hard gates remain in individual scanners / apply_*.py. Do not invent content.")
    print("=" * 70)
    print()
    print("SYSTEM NEXT ACTION (critical path; human only; do not invent credentials):")
    print("  Primary blocker remains STALL_OAUTH_IDLE: set three YouTube OAuth secrets")
    print("  (YOUTUBE_CLIENT_ID, YOUTUBE_CLIENT_SECRET, YOUTUBE_REFRESH_TOKEN) then")
    print("  dispatch youtube-production.yml with execute=true once (privacy stays private).")
    print("  Start: python3 tools/human_next_action.py")
    print("  Or:    python3 tools/oauth_complete_guide.py")
    print("  Estimated one-time human minutes: 10–20. This unblocks the first private video.")
    print("  Packet-level review minutes below are secondary while the stall persists.")
    print()
    print("=" * 70)
    print()

    prioritized = estimate_remaining(packet)
    total = sum(r for _, r, _, _ in prioritized)
    print(f"Estimated total remaining human review minutes (packet): ~{total:.1f}")
    print()
    print("Prioritized stages (highest remaining first):")
    for i, (key, mins, label, tool) in enumerate(prioritized, 1):
        if mins > 0.1:
            print(f"  {i:2d}. {label:40s} ~{mins:4.1f} min")
            cmd = recommended_command(key, tool, packet)
            print(f"      suggested: {cmd}")
    print()
    print("Or run the full suite once: python3 tools/spotcheck_suite.py", packet)
    print("Focus human time on the top items. After review, re-run this dashboard.")
    print("Once OAuth secrets are set and a video id exists, remaining minutes drop further.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
