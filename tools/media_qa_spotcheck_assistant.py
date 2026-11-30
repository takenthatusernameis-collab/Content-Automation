#!/usr/bin/env python3
"""Print a structured media QA spot-check list.

Runs the existing media_qa.py and surfaces the gate, key hard checks, and soft reports
(levels, silence, suggested commands) as a structured list with soft flags.
So a human can confirm media readiness faster than reading the full detailed report.
Hard gates remain in media_qa.py. Does not invent media, write files, or call YouTube.
Reduces recurring media QA review minutes across future videos.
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
        description="Print structured media QA spot-check (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}")
        return 1

    print("MEDIA QA SPOTCHECK ASSISTANT (structured review list; no invent, no write)")
    print(f"Packet: {packet}")
    print("Surfaces media_qa.py gate and key checks / soft levels.")
    print("Hard gates remain in media_qa.py. Never runs ffmpeg or bumps status.")
    print("Do not invent media or treat a report as a pass.")
    print("=" * 70)
    print()

    cmd = [sys.executable, str(TOOLS / "media_qa.py"), str(packet)]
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
        print(f"Failed to run media_qa.py: {e}")
        print("Soft flags:")
        print("  - media_qa_run_failed")
        return 1

    gate = "unknown"
    drop = "unknown"
    ready = "unknown"
    export_present = "unknown"
    export_decodable = "unknown"
    flags = []
    key_checks = []

    for line in output.splitlines():
        line_s = line.strip()
        line_l = line_s.lower()
        if line_l.startswith("gate:"):
            gate = line.split(":", 1)[1].strip()
        elif line_l.startswith("drop:"):
            drop = line.split(":", 1)[1].strip()
        elif line_l.startswith("ready_to_assemble:"):
            ready = line.split(":", 1)[1].strip()
        elif line_l.startswith("export:") and "present=" in line_l:
            export_present = "yes" if "present=yes" in line_l else "no"
            export_decodable = "yes" if "decodable=yes" in line_l else "no"
        elif line_s.startswith("- "):
            # Capture key or failing checks
            parts = line_s[2:].split(":", 1)
            if len(parts) == 2:
                name = parts[0].strip()
                detail = parts[1].strip()
                status = "PASS" if name.startswith("PASS") or "PASS" in name else ("FAIL" if "FAIL" in name else "soft")
                # Normalize name
                clean_name = name.replace("PASS ", "").replace("FAIL ", "").strip()
                key_checks.append((clean_name, status, detail))
                # Soft flags for non-PASS hard or notable soft
                if "FAIL" in name or (status != "PASS" and any(k in clean_name for k in ("peak", "rms", "silence", "clip", "leading", "trailing"))):
                    flags.append(f"{clean_name}_not_ok")

    print(f"  Media QA gate: {gate}")
    print(f"  Drop: {drop}")
    print(f"  Ready to assemble: {ready}")
    print(f"  Export present: {export_present}")
    print(f"  Export decodable: {export_decodable}")
    print()
    print("Key checks:")
    for name, status, detail in key_checks[:15]:  # limit for brevity
        print(f"  - {status:4s} {name}: {detail[:80]}")
    if len(key_checks) > 15:
        print(f"  ... and {len(key_checks)-15} more (see full media_qa.py)")

    if gate != "PASS":
        flags.append(f"gate_{gate.lower()}")
    if ready != "yes":
        flags.append("not_ready_to_assemble")
    if export_present == "yes" and export_decodable == "no":
        flags.append("export_not_decodable")

    print()
    if flags:
        print("Soft flags (human still verifies; do not invent media):")
        for f in flags:
            print(f"  - {f}")
    else:
        print("No soft flags raised (media_qa reports PASS).")
    print()
    print("These flags are soft hints only. Use tools/media_qa.py for the hard gate.")
    print("Spot-check time is reduced by scanning this list instead of the full detailed report.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
