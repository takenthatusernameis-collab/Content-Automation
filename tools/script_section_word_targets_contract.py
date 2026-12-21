#!/usr/bin/env python3
"""Contract for script_section_word_targets.py (soft, fail-closed)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def main() -> int:
    tool = Path(__file__).parent / "script_section_word_targets.py"
    # Help must exist
    r = subprocess.run([sys.executable, str(tool), "--help"], capture_output=True, text=True)
    if r.returncode != 0 or "target" not in r.stdout.lower():
        print("FAIL: --help missing or unexpected")
        return 1
    # Optional packet is fine (does not fail)
    r = subprocess.run([sys.executable, str(tool)], capture_output=True, text=True)
    if r.returncode != 0:
        print("FAIL: expected zero on no-packet run")
        return 1
    print("PASS: script_section_word_targets contract (soft)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
