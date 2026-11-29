#!/usr/bin/env python3
"""Print a structured packet completeness spot-check list.

Checks for the presence of key production files in a packet folder.
Prints a list of expected files and soft flags for missing ones so a human
can quickly confirm a packet is ready for review instead of manual ls.
Hard gates remain elsewhere. Does not invent content or write files.
Reduces recurring packet readiness verification minutes across future videos.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

EXPECTED = [
    "idea.md",
    "research.md",
    "script.md",
    "publish.md",
    "assets.md",
    "captions.srt",
    "thumbnail.png",
    "metadata.json",
    "upload_state.json",
]

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Print structured packet completeness spot-check (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}")
        return 1

    print("PACKET COMPLETENESS ASSISTANT (structured review list; no invent, no write)")
    print(f"Packet: {packet}")
    print("Checks presence of key files only. Hard gates remain in other tools.")
    print("Do not invent missing files.")
    print("=" * 70)
    print()

    missing = []
    present = []
    for name in EXPECTED:
        path = packet / name
        if path.is_file():
            present.append(name)
            print(f"  [present] {name}")
        else:
            missing.append(name)
            print(f"  [MISSING] {name}")

    print()
    if missing:
        print("Soft flags (human still verifies; do not invent files):")
        for m in missing:
            print(f"  - missing_{m.replace('.', '_')}")
    else:
        print("No soft flags raised (all expected files present).")
    print()
    print("These flags are soft hints only. Confirm content quality with other assistants.")
    print("Spot-check time is reduced by scanning this list instead of manual directory inspection.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
