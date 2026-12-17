#!/usr/bin/env python3
"""Reliability lock for tools/portfolio_labor_summary.py.

Asserts the tool exists, exits 0 on a dummy videos/ with one packet, prints the expected header,
mentions packets, estimated minutes, recommended next, and soft/no-invent declaration.
Does not invent content, poll secrets, or dispatch. Soft only.
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "portfolio_labor_summary.py"


def main() -> int:
    if not TOOL.is_file():
        print("FAIL: tools/portfolio_labor_summary.py missing")
        return 1

    with tempfile.TemporaryDirectory() as tmp:
        videos = Path(tmp) / "videos"
        videos.mkdir()
        packet = videos / "dummy-packet"
        packet.mkdir()
        (packet / "idea.md").write_text("# Dummy idea\n", encoding="utf-8")

        try:
            proc = subprocess.run(
                [sys.executable, str(TOOL), "--videos", str(videos)],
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
            "PORTFOLIO LABOR SUMMARY",
            "Videos dir:",
            "Soft only",
            "no invent",
            "## PACKETS",
            "## ESTIMATED TOTAL REMAINING MINUTES",
            "## RECOMMENDED NEXT",
        ]
        missing = [r for r in required if r not in out]
        if missing:
            print(f"FAIL: missing expected strings: {missing}")
            print(out[:800])
            return 1

        print("PASS: portfolio_labor_summary.py exists, exits 0, header present, packets/minutes/next sections present, soft/no-invent declared.")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
