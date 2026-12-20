#!/usr/bin/env python3
"""Contract for script_claim_expander.py (soft, fail-closed)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def main() -> int:
    tool = Path(__file__).parent / "script_claim_expander.py"
    # Missing packet must fail closed
    r = subprocess.run([sys.executable, str(tool), "/nonexistent/packet"], capture_output=True, text=True)
    if r.returncode == 0:
        print("FAIL: expected non-zero on missing packet")
        return 1
    # Help must exist
    r = subprocess.run([sys.executable, str(tool), "--help"], capture_output=True, text=True)
    if r.returncode != 0 or "expand" not in r.stdout.lower():
        print("FAIL: --help missing or unexpected")
        return 1
    print("PASS: script_claim_expander contract (soft, fail-closed)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
