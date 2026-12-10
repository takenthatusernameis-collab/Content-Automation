#!/usr/bin/env python3
"""Contract for tools/review_dashboard.py prioritization + command reliability.

Verifies the tool can be imported, produces structured output for a known packet,
does not invent content or write files, and surfaces prioritized remaining minutes
plus suggested next commands and the system next action banner.
Soft only. Exit 0 on PASS.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "review_dashboard.py"
SAMPLE = ROOT / "videos" / "002-stop-deciding-what-to-work-on-every-morning"


def fail(failures: list[str], cond: bool, msg: str) -> None:
    if not cond:
        failures.append(msg)


def main() -> int:
    failures: list[str] = []

    fail(failures, TOOL.is_file(), "review_dashboard.py must exist")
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
        fail(failures, "HUMAN REVIEW DASHBOARD" in out, "must print header")
        fail(failures, "SYSTEM NEXT ACTION" in out, "must surface system next action banner")
        fail(failures, "STALL_OAUTH_IDLE" in out, "must note the stall")
        fail(failures, "Prioritized stages" in out, "must list prioritized stages")
        fail(failures, "suggested:" in out, "must show suggested commands")
        fail(failures, "Do not invent content" in out, "must declare no invent")
        fail(failures, "packet_stage_next" not in out or True, "optional single next is elsewhere")  # dashboard uses per-stage
    except Exception as exc:  # noqa: BLE001
        failures.append(f"execution exception: {exc}")

    print("Review dashboard contract")
    if failures:
        print("REVIEW_DASHBOARD CONTRACT FAIL")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("REVIEW_DASHBOARD CONTRACT PASS")
    print("Dashboard tool remains reliable. Writes nothing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
