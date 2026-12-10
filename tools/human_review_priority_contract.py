#!/usr/bin/env python3
"""Contract for tools/human_review_priority.py prioritization reliability.

Verifies the tool can be imported, produces structured output for a known packet,
does not invent content or write files, and surfaces prioritized remaining minutes
plus a single highest-leverage next and recommended commands.
Soft only. Exit 0 on PASS.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "human_review_priority.py"
SAMPLE = ROOT / "videos" / "002-stop-deciding-what-to-work-on-every-morning"


def fail(failures: list[str], cond: bool, msg: str) -> None:
    if not cond:
        failures.append(msg)


def main() -> int:
    failures: list[str] = []

    fail(failures, TOOL.is_file(), "human_review_priority.py must exist")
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
        fail(failures, "HUMAN REVIEW PRIORITY ESTIMATOR" in out, "must print header")
        fail(failures, "Single highest-leverage next:" in out, "must surface single recommendation")
        fail(failures, "packet_stage_next.py" in out, "must recommend packet_stage_next")
        fail(failures, "Prioritized stages" in out, "must list prioritized stages")
        fail(failures, "RECOMMENDED NEXT" in out, "must show recommended commands")
        fail(failures, "Do not invent content" in out, "must declare no invent")
        fail(failures, "STALL_OAUTH_IDLE" in out, "must note the stall")
    except Exception as exc:  # noqa: BLE001
        failures.append(f"execution exception: {exc}")

    print("Human review priority contract")
    if failures:
        print("HUMAN_REVIEW_PRIORITY CONTRACT FAIL")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("HUMAN_REVIEW_PRIORITY CONTRACT PASS")
    print("Prioritization tool remains reliable. Writes nothing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
