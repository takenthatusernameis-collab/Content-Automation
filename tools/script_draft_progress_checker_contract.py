#!/usr/bin/env python3
"""Contract for script_draft_progress_checker.py (soft, fail-closed)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def main() -> int:
    tool = Path(__file__).parent / "script_draft_progress_checker.py"
    # Help must exist
    r = subprocess.run([sys.executable, str(tool), "--help"], capture_output=True, text=True)
    if r.returncode != 0 or "progress" not in r.stdout.lower():
        print("FAIL: --help missing or unexpected")
        return 1
    # Missing packet must fail closed
    r = subprocess.run([sys.executable, str(tool)], capture_output=True, text=True)
    if r.returncode == 0:
        print("FAIL: expected non-zero on missing packet")
        return 1
    print("PASS: script_draft_progress_checker contract (soft)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
