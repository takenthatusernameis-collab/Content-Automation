#!/usr/bin/env python3
"""Contract for narration_review_assistant.py: fail-closed on missing packet, help works."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

TOOL = Path(__file__).parent / "narration_review_assistant.py"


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
    if code != 0 or ("review" not in out.lower() and "narration" not in out.lower() and "assistant" not in out.lower()):
        print("FAIL: --help", file=sys.stderr)
        return 1

    # Missing path must fail closed
    code, out = run("/nonexistent/packet/path")
    if code == 0:
        print("FAIL: missing path should exit non-zero", file=sys.stderr)
        return 1

    print("PASS: narration_review_assistant contract (fail-closed + help)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
