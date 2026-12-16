#!/usr/bin/env python3
"""Reliability lock for tools/research_labor_action_plan.py.

Asserts the tool exists, exits 0 on a dummy packet, prints expected header,
mentions packet, soft flags, prioritized actions, recommended next, and soft/no-invent.
Does not invent content, poll secrets, or dispatch. Soft only.
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "research_labor_action_plan.py"


def main() -> int:
    if not TOOL.is_file():
        print("FAIL: tools/research_labor_action_plan.py missing")
        return 1

    with tempfile.TemporaryDirectory() as tmp:
        packet = Path(tmp) / "dummy-packet"
        packet.mkdir()
        (packet / "idea.md").write_text("# Idea\n\nMechanism: test\n", encoding="utf-8")

        try:
            proc = subprocess.run(
                [sys.executable, str(TOOL), str(packet)],
                cwd=ROOT,
                capture_output=True,
                text=True,
                timeout=30,
                check=False,
            )
        except Exception as exc:  # noqa: BLE001
            print(f"FAIL: exception running tool: {exc}")
            return 1

        out = (proc.stdout or "") + (proc.stderr or "")
        if proc.returncode != 0:
            print(f"FAIL: exit {proc.returncode}")
            print(out[:500])
            return 1

        required = [
            "RESEARCH LABOR ACTION PLAN",
            "Packet:",
            "Soft only",
            "no invent",
            "## SOFT FLAGS",
            "## PRIORITIZED ACTIONS",
            "## RECOMMENDED NEXT",
        ]
        missing = [r for r in required if r not in out]
        if missing:
            print(f"FAIL: missing expected strings: {missing}")
            print(out[:800])
            return 1

        print("PASS: research_labor_action_plan.py exists, exits 0, header present, packet referenced, soft flags/actions/next present, soft/no-invent declared.")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
