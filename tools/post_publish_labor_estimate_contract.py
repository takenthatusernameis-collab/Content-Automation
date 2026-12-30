#!/usr/bin/env python3
"""Contract for post_publish_labor_estimate.py: fail-closed on missing packet, help works."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

TOOL = Path(__file__).parent / "post_publish_labor_estimate.py"


def run(*args: str) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(TOOL), *args],
        capture_output=True,
        text=True,
        timeout=10,
    )
    return proc.returncode, proc.stdout + proc.stderr


def main() -> int:
    # Help must succeed
    code, out = run("--help")
    if code != 0 or "estimate" not in out.lower() and "labor" not in out.lower() and "post" not in out.lower():
        print("FAIL: --help", file=sys.stderr)
        return 1

    # Missing path must fail closed
    code, out = run("/nonexistent/packet/path")
    if code == 0:
        print("FAIL: missing path should exit non-zero", file=sys.stderr)
        return 1

    print("PASS: post_publish_labor_estimate contract (fail-closed + help)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
