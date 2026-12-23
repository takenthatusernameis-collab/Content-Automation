#!/usr/bin/env python3
"""Contract for post_publish_full_check.py: fail-closed on missing packet, help works."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

TOOL = Path(__file__).parent / "post_publish_full_check.py"


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(TOOL), *args], capture_output=True, text=True)


def main() -> int:
    # Help
    r = run("--help")
    if r.returncode != 0 or "packet" not in r.stdout.lower():
        print("FAIL: help", file=sys.stderr)
        return 1

    # Fail-closed on missing
    r = run("/nonexistent/packet/path")
    if r.returncode == 0:
        print("FAIL: should fail on missing dir", file=sys.stderr)
        return 1

    print("PASS: contract (help + fail-closed)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
