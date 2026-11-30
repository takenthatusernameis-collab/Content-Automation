#!/usr/bin/env python3
"""Print a structured timeline spot-check list.

Runs the existing timeline.py --dry-run and surfaces ready_to_assemble, VO presence,
cards mapping, spoken/export estimates, and clock as a structured list with soft flags.
So a human can confirm timeline readiness faster than reading the full markdown.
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
        description="Print structured timeline spot-check (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}")
        return 1

    print("TIMELINE SPOTCHECK ASSISTANT (structured review list; no invent, no write)")
    print(f"Packet: {packet}")
    print("Surfaces timeline.py dry-run key status and estimates.")
    print("Hard planning remains in timeline.py. Never writes timeline.md or runs ffmpeg.")
    print("Do not invent media or treat a report as a pass.")
    print("=" * 70)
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
        print("Soft flags:")
        print("  - timeline_run_failed")
        return 1

    ready = "unknown"
    vo_on_disk = "unknown"
    cards = "unknown"
    spoken = "unknown"
    export = "unknown"
    clock = "unknown"
    flags = []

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

    print(f"  Ready to assemble: {ready}")
    print(f"  VO on disk: {vo_on_disk}")
    print(f"  Cards: {cards}")
    print(f"  Spoken estimate: {spoken}")
    print(f"  Export estimate: {export}")
    print(f"  Clock: {clock}")
    print()

    if ready != "yes":
        flags.append("not_ready_to_assemble")
    if vo_on_disk != "yes":
        flags.append("vo_missing")
    if "/" in cards:
        ready_c, planned_c = cards.split("/", 1)
        if ready_c.strip() != planned_c.strip() and planned_c.strip() != "0":
            flags.append("cards_incomplete")

    if flags:
        print("Soft flags (human still verifies; do not invent media):")
        for f in flags:
            print(f"  - {f}")
    else:
        print("No soft flags raised (timeline reports ready_to_assemble=yes).")
    print()
    print("These flags are soft hints only. Use tools/timeline.py for the full cut list.")
    print("Spot-check time is reduced by scanning this list instead of the full timeline markdown.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
