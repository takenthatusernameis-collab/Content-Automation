#!/usr/bin/env python3
"""Reliability lock for tools/unified_labor_action_plan.py.

Asserts the tool exists, exits 0 on a dummy packet, prints the expected header,
mentions packet, aggregated flags/actions, recommended next, estimated remaining minutes, and soft/no-invent declaration.
Does not invent content, poll secrets, or dispatch. Soft only.
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "unified_labor_action_plan.py"


def main() -> int:
    if not TOOL.is_file():
        print("FAIL: tools/unified_labor_action_plan.py missing")
        return 1

    with tempfile.TemporaryDirectory() as tmp:
        packet = Path(tmp) / "dummy-packet"
        packet.mkdir()
        (packet / "script.md").write_text("# Dummy\n\n## Hook\nWORDS:\nHello world.\n", encoding="utf-8")

        try:
            proc = subprocess.run(
                [sys.executable, str(TOOL), str(packet)],
                cwd=ROOT,
                capture_output=True,
                text=True,
                timeout=60,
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
            "UNIFIED LABOR ACTION PLAN",
            "Packet:",
            "Discovered plans:",
            "Soft only",
            "no invent",
            "## STAGE FLAGS",
            "## TOP PRIORITIZED ACTIONS",
            "## ESTIMATED REMAINING MINUTES",
            "## RECOMMENDED NEXT",
        ]
        missing = [r for r in required if r not in out]
        if missing:
            print(f"FAIL: missing expected strings: {missing}")
            print(out[:800])
            return 1

        print("PASS: unified_labor_action_plan.py exists, exits 0, header present, packet referenced, aggregated sections present (incl. estimated minutes), soft/no-invent declared.")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
