#!/usr/bin/env python3
"""Fail-closed contract for idea_labor_action_plan.py.

Asserts the tool exists, exits 0 on a dummy packet, prints the expected header,
packet path, soft flags line, prioritized actions section, recommended next,
and soft/no-invent language. Does not invent content.
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "idea_labor_action_plan.py"


def main() -> int:
    if not TOOL.is_file():
        print("FAIL: tool missing", file=sys.stderr)
        return 1

    with tempfile.TemporaryDirectory() as tmp:
        packet = Path(tmp) / "dummy-packet"
        packet.mkdir()
        # Minimal dummy so the tool runs (missing idea.md is valid soft case)
        # or with empty idea.md
        (packet / "idea.md").write_text("# dummy idea\n", encoding="utf-8")

        proc = subprocess.run(
            [sys.executable, str(TOOL), str(packet)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )
        out = (proc.stdout or "") + "\n" + (proc.stderr or "")
        if proc.returncode != 0:
            print(f"FAIL: exit {proc.returncode}\n{out}", file=sys.stderr)
            return 1

        required = [
            "IDEA LABOR ACTION PLAN",
            "Packet:",
            "Soft flags:",
            "## PRIORITIZED ACTIONS",
            "## RECOMMENDED NEXT",
            "Soft only",
            "Do not invent",
        ]
        missing = [r for r in required if r not in out]
        if missing:
            print(f"FAIL: missing phrases: {missing}\n---\n{out}", file=sys.stderr)
            return 1

    print("PASS: idea_labor_action_plan contract")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
