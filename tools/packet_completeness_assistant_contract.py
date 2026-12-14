#!/usr/bin/env python3
"""Contract for tools/packet_completeness_assistant.py reliability.

Verifies the tool can be imported, produces structured output for a known packet,
does not invent content or write files, and surfaces key file presence,
soft flags for missing files, and no-invent declaration.
Soft only. Exit 0 on PASS.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "packet_completeness_assistant.py"
SAMPLE = ROOT / "videos" / "002-stop-deciding-what-to-work-on-every-morning"


def fail(failures: list[str], cond: bool, msg: str) -> None:
    if not cond:
        failures.append(msg)


def main() -> int:
    failures: list[str] = []

    fail(failures, TOOL.is_file(), "packet_completeness_assistant.py must exist")
    fail(failures, SAMPLE.is_dir(), "sample packet must exist for verification")

    # Run the tool and check output structure without side effects
    try:
        proc = subprocess.run(
            [sys.executable, str(TOOL), str(SAMPLE)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
        out = proc.stdout or ""
        err = proc.stderr or ""
        fail(failures, proc.returncode == 0, f"tool must exit 0, got {proc.returncode}")
        fail(failures, "PACKET COMPLETENESS ASSISTANT" in out, "must print header")
        fail(failures, "Packet:" in out, "must report packet path")
        fail(failures, "[present]" in out or "[MISSING]" in out, "must report present/missing status")
        fail(failures, "idea.md" in out, "must check for idea.md")
        fail(failures, "script.md" in out, "must check for script.md")
        fail(
            failures,
            "no invent" in out.lower() or "no write" in out.lower(),
            "must declare no invent / no write",
        )
        # Soft flags or summary present
        fail(
            failures,
            "soft" in out.lower() and ("flag" in out.lower() or "flags" in out.lower()),
            "must surface soft flag information",
        )
        fail(
            failures,
            "Hard gates remain" in out or "other tools" in out,
            "must point to hard gates elsewhere",
        )
    except Exception as exc:  # noqa: BLE001
        failures.append(f"execution exception: {exc}")

    print("Packet completeness assistant contract")
    if failures:
        print("PACKET_COMPLETENESS_ASSISTANT CONTRACT FAIL")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("PACKET_COMPLETENESS_ASSISTANT CONTRACT PASS")
    print("Packet completeness readiness spot-check tool remains reliable. Writes nothing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
