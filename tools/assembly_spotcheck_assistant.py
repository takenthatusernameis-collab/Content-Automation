#!/usr/bin/env python3
"""Print a structured assembly / encode readiness spot-check list.

Runs the existing assemble.py dry-run (does not execute ffmpeg) and surfaces
the gate status, media_qa, ready_to_assemble, ffmpeg presence, and export
presence as a structured list with soft flags.
So a human can confirm assembly readiness faster than reading the full recipe.
Hard gates remain in assemble.py / media_qa.py. Does not invent media, write
files, or call YouTube.
Reduces recurring assembly readiness verification minutes across future videos.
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
        description="Print structured assembly readiness spot-check (no invent, no write, no execute)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}")
        return 1

    print("ASSEMBLY SPOTCHECK ASSISTANT (structured review list; no invent, no write, no encode)")
    print(f"Packet: {packet}")
    print("Surfaces assemble.py dry-run gate / media_qa / ready_to_assemble / export.")
    print("Hard gates remain in assemble.py / media_qa.py. Default mode never runs ffmpeg.")
    print("Do not invent media or treat a recipe as a master.")
    print("=" * 70)
    print()

    cmd = [sys.executable, str(TOOLS / "assemble.py"), str(packet)]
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
        print(f"Failed to run assemble.py: {e}")
        print("Soft flags:")
        print("  - assemble_run_failed")
        return 1

    gate = "unknown"
    media_qa = "unknown"
    ready = "unknown"
    ffmpeg = "unknown"
    export_present = "unknown"
    flags = []

    for line in output.splitlines():
        line_l = line.lower().strip()
        if line_l.startswith("gate:"):
            gate = line.split(":", 1)[1].strip()
        elif line_l.startswith("media_qa:"):
            media_qa = line.split(":", 1)[1].strip()
        elif line_l.startswith("ready_to_assemble:"):
            ready = line.split(":", 1)[1].strip()
        elif line_l.startswith("ffmpeg:"):
            ffmpeg = line.split(":", 1)[1].strip()
        elif line_l.startswith("export:") and "present=" in line_l:
            export_present = "yes" if "present=yes" in line_l else "no"

    print(f"  Assemble gate: {gate}")
    print(f"  Media QA: {media_qa}")
    print(f"  Ready to assemble: {ready}")
    print(f"  ffmpeg on PATH: {ffmpeg}")
    print(f"  Export present: {export_present}")

    if gate in ("HOLD_MEDIA", "HOLD_FFMPEG"):
        flags.append(f"gate_{gate.lower()}")
    elif gate == "unknown":
        flags.append("gate_unknown")
    if media_qa != "PASS":
        flags.append(f"media_qa_{media_qa.lower()}")
    if ready != "yes":
        flags.append("not_ready_to_assemble")
    if ffmpeg != "yes":
        flags.append("ffmpeg_missing")
    if export_present == "no" and gate not in ("HOLD_MEDIA", "HOLD_FFMPEG"):
        flags.append("export_not_present")

    print()
    if flags:
        print("Soft flags (human still verifies; do not invent media):")
        for f in flags:
            print(f"  - {f}")
    else:
        print("No soft flags raised (assemble reports READY_TO_ENCODE or EXPORT_EXISTS with PASS media_qa).")
    print()
    print("These flags are soft hints only. Use tools/assemble.py and tools/media_qa.py for hard checks.")
    print("Spot-check time is reduced by scanning this list instead of the full dry-run recipe.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
