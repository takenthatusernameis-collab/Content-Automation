#!/usr/bin/env python3
"""Run only the highest-priority spot-check assistants for a packet.

Uses the shared labor-map midpoint + file-presence estimates from labor_estimates.py
to identify stages with remaining minutes above a threshold, then runs only those
spotcheck assistants (via subprocess) and prints their reports plus a compact summary.

When listing stages, also shows the shared recommended_command (script stages route
to script_labor_action_plan.py) so the human sees the highest-value next tool.

Does not invent content, rewrite files, or call YouTube. Hard gates remain elsewhere.
Reduces recurring review scan + invocation overhead by skipping clean/low-remaining stages.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

from labor_estimates import estimate_remaining, recommended_command

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"

def run_assistant(script: str, packet: Path) -> tuple[int, str]:
    cmd = [sys.executable, str(TOOLS / script), str(packet)]
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=60,
            cwd=str(ROOT),
        )
        output = result.stdout + (result.stderr or "")
        return result.returncode, output
    except Exception as e:
        return 1, f"Failed to run {script}: {e}\n"

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run only high-remaining-minutes spotchecks (prioritized; no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    parser.add_argument(
        "--threshold",
        type=float,
        default=0.5,
        help="Minimum remaining minutes to include a stage (default 0.5)",
    )
    parser.add_argument(
        "--max",
        type=int,
        default=5,
        help="Maximum number of stages to run (default 5)",
    )
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}")
        return 1

    print("PRIORITIZED SPOTCHECK (high-remaining stages only; no invent, no write)")
    print(f"Packet: {packet}")
    print(f"Threshold: >{args.threshold} min remaining; max {args.max} stages")
    print("Hard gates remain in individual scanners / apply_*.py. Soft flags only.")
    print("=" * 70)
    print()
    print("SYSTEM NEXT ACTION (critical path; human only; do not invent credentials):")
    print("  Primary blocker remains STALL_OAUTH_IDLE: set three YouTube OAuth secrets")
    print("  (YOUTUBE_CLIENT_ID, YOUTUBE_CLIENT_SECRET, YOUTUBE_REFRESH_TOKEN) then")
    print("  dispatch youtube-production.yml with execute=true once (privacy stays private).")
    print("  Start: python3 tools/human_next_action.py")
    print("  Or:    python3 tools/oauth_complete_guide.py")
    print("  Estimated one-time human minutes: 10–20. This unblocks the first private video.")
    print("  Packet-level prioritized reviews below are secondary while the stall persists.")
    print()
    print("=" * 70)
    print()

    prioritized = estimate_remaining(packet)
    to_run = [(key, mins, label, tool) for key, mins, label, tool in prioritized if mins > args.threshold][: args.max]

    if not to_run:
        print("No stages above threshold. Packet looks low-remaining.")
        print("Run full suite if desired: python3 tools/spotcheck_suite.py", packet)
        return 0

    print(f"Running {len(to_run)} high-priority stage(s):")
    for key, mins, label, tool in to_run:
        cmd = recommended_command(key, tool, packet)
        print(f"  - {label} (~{mins:.1f} min) -> {cmd}")
    print()

    for key, mins, label, tool in to_run:
        print(f"\n{'=' * 20} {label.upper()} (~{mins:.1f} min) {'=' * 20}\n")
        rc, output = run_assistant(tool, packet)
        print(output.rstrip())
        print()

    print("=" * 70)
    print("Prioritized run complete. Focus human time on any soft flags above.")
    print("Re-run after fixes, or use review_dashboard.py / full spotcheck_suite.py for the rest.")
    print("Once OAuth is set, remaining minutes drop further.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
