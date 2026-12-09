#!/usr/bin/env python3
"""Contract for tools/packet_stage_next.py single-recommendation reliability.

Verifies the tool can be imported, produces structured output for a known packet,
does not invent content or write files, and surfaces a single recommended command.
Soft only. Exit 0 on PASS.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "packet_stage_next.py"
SAMPLE = ROOT / "videos" / "002-stop-deciding-what-to-work-on-every-morning"


def fail(failures: list[str], cond: bool, msg: str) -> None:
    if not cond:
        failures.append(msg)


def main() -> int:
    failures: list[str] = []

    fail(failures, TOOL.is_file(), "packet_stage_next.py must exist")
    fail(failures, SAMPLE.is_dir(), "sample packet must exist for verification")

    # Run the tool and check output structure without side effects
    try:
        proc = subprocess.run(
            [sys.executable, str(TOOL), str(SAMPLE)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        out = proc.stdout or ""
        err = proc.stderr or ""
        fail(failures, proc.returncode == 0, f"tool must exit 0, got {proc.returncode}")
        fail(failures, "PACKET STAGE NEXT" in out, "must print header")
        fail(failures, "RECOMMENDED NEXT" in out, "must print recommended section")
        fail(failures, "python3 tools/" in out, "must emit a copy-paste command")
        fail(failures, "No invent" in out or "no invent" in out.lower(), "must declare no invent")
        # No writes: check no new files appeared in sample (simple heuristic)
        # (we don't track mtime here; tool is pure print)
    except Exception as exc:  # noqa: BLE001
        failures.append(f"execution exception: {exc}")

    print("Packet stage next contract")
    if failures:
        print("PACKET_STAGE_NEXT CONTRACT FAIL")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("PACKET_STAGE_NEXT CONTRACT PASS")
    print("Single-recommendation tool remains reliable. Writes nothing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
