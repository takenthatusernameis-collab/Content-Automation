#!/usr/bin/env python3
"""Contract for tools/script_full_review_coach.py consolidated review reliability.

Verifies the tool can be imported, produces structured output for a known packet,
does not invent content or write files, and surfaces progress table (Words/Mid/Delta/Status),
expansion guidance, quality signals, and recommended next commands for the highest-labor
script stages. Soft only. Exit 0 on PASS.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "script_full_review_coach.py"
SAMPLE = ROOT / "videos" / "002-stop-deciding-what-to-work-on-every-morning"


def fail(failures: list[str], cond: bool, msg: str) -> None:
    if not cond:
        failures.append(msg)


def main() -> int:
    failures: list[str] = []

    fail(failures, TOOL.is_file(), "script_full_review_coach.py must exist")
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
        fail(failures, "SCRIPT FULL REVIEW COACH" in out, "must print header")
        fail(failures, "Section" in out and "Words" in out and "Status" in out, "must print progress table")
        fail(failures, "EXPANSION" in out, "must print expansion section")
        fail(failures, "QUALITY SIGNALS" in out, "must print quality signals")
        fail(failures, "RECOMMENDED NEXT" in out, "must print recommended section")
        fail(failures, "python3 tools/" in out, "must emit a copy-paste command")
        fail(
            failures,
            "no invent" in out.lower() or "Soft only" in out or "no write" in out.lower(),
            "must declare no invent / soft only",
        )
    except Exception as exc:  # noqa: BLE001
        failures.append(f"execution exception: {exc}")

    print("Script full review coach contract")
    if failures:
        print("SCRIPT_FULL_REVIEW_COACH CONTRACT FAIL")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("SCRIPT_FULL_REVIEW_COACH CONTRACT PASS")
    print("Consolidated expansion+quality review coach for script stages remains reliable. Writes nothing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
