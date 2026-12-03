#!/usr/bin/env python3
"""Prioritize unblocked improvements while STALL_OAUTH_IDLE persists.

Reads labor_reduction_map and capability gaps to suggest one high-leverage
local improvement that compounds across future videos without requiring
credentials or media materialization.
Does not invent content, poll secrets, or modify files.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(script: str) -> str:
    proc = subprocess.run(
        [sys.executable, str(ROOT / "tools" / script)],
        cwd=ROOT,
        text=True,
        capture_output=True,
    )
    return proc.stdout


def main() -> int:
    print("UNBLOCKED PRIORITY (local compounding improvements only)")
    print("Current primary blocker is human OAuth; these are secondary.")
    print()
    gap = run("capability_gap_hint.py")
    print("--- from capability_gap_hint ---")
    print(gap.strip())
    print()
    print("Recommendation: Choose the smallest PLAN_BUILT or READY_FOR_MEDIA")
    print("item that reduces minutes in docs/labor_reduction_map.md for")
    print("future packets. Avoid status-tool polish (see saturation_guard.py).")
    print("After first publish, post-publish path becomes the priority.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
