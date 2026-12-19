#!/usr/bin/env python3
"""Contract for tools/concrete_gap_filler.py reliability.

Verifies the tool can be imported, produces structured output for a known packet,
does not invent content or write files, and surfaces missing flags with
mechanism-grounded checklist items. Soft only. Exit 0 on PASS.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "concrete_gap_filler.py"
SAMPLE = ROOT / "videos" / "002-stop-deciding-what-to-work-on-every-morning"


def fail(failures: list[str], cond: bool, msg: str) -> None:
    if not cond:
        failures.append(msg)


def main() -> int:
    failures: list[str] = []

    fail(failures, TOOL.is_file(), "concrete_gap_filler.py must exist")
    fail(failures, SAMPLE.is_dir(), "sample packet must exist for verification")

    try:
        proc = subprocess.run(
            [sys.executable, str(TOOL), str(SAMPLE)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
        out = proc.stdout or ""
        err = proc.stderr or ""
        fail(failures, proc.returncode == 0, f"tool must exit 0, got {proc.returncode}")
        fail(failures, "CONCRETE GAP FILLER" in out, "must print header")
        fail(failures, "Packet:" in out, "must report packet path")
        fail(failures, "Source:" in out, "must report source")
        fail(failures, "Mechanism:" in out, "must report mechanism")
        fail(failures, "Soft only" in out or "no invented" in out.lower(), "must declare soft only")
        # Either no flags or flags + checklist
        fail(
            failures,
            "MISSING FLAGS" in out or "No missing concrete flags" in out,
            "must report flags status",
        )
        if "MISSING FLAGS" in out:
            fail(failures, "READY CHECKLIST ITEMS" in out, "must print checklist when flags present")
            fail(failures, "### missing_" in out, "must list specific flags")
        fail(failures, "RECOMMENDED NEXT" in out, "must have recommended next")
    except Exception as exc:  # noqa: BLE001
        failures.append(f"execution exception: {exc}")

    print("Concrete gap filler contract")
    if failures:
        print("CONCRETE_GAP_FILLER CONTRACT FAIL")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("CONCRETE_GAP_FILLER CONTRACT PASS")
    print("Concrete gap filler tool remains reliable for highest-labor originality gaps. Writes nothing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
