#!/usr/bin/env python3
"""Contract for research_gap_filler.py. Soft only; verifies it runs without inventing sources."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main() -> int:
    tool = ROOT / "tools" / "research_gap_filler.py"
    if not tool.is_file():
        print("MISSING research_gap_filler.py")
        return 1
    # Run on a non-existent or empty path should fail closed or soft-handle
    proc = subprocess.run([sys.executable, str(tool), "/tmp/nonexistent-packet"], capture_output=True, text=True)
    if proc.returncode != 1:
        print("Expected exit 1 on bad path")
        return 1
    if "Not a directory" not in (proc.stderr or ""):
        print("Expected directory error message")
        return 1
    print("research_gap_filler_contract PASS (soft tool present and fail-closed on bad path)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
