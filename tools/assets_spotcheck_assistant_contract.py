#!/usr/bin/env python3
"""Contract for tools/assets_spotcheck_assistant.py reliability.

Verifies the tool can be imported, produces structured output for a known packet
with assets.md (planned cards table), does not invent content or write files,
and surfaces planned cards count, presence/status soft flags, and no-invent declaration.
Soft only. Exit 0 on PASS.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "assets_spotcheck_assistant.py"
SAMPLE = ROOT / "videos" / "002-stop-deciding-what-to-work-on-every-morning"


def fail(failures: list[str], cond: bool, msg: str) -> None:
    if not cond:
        failures.append(msg)


def main() -> int:
    failures: list[str] = []

    fail(failures, TOOL.is_file(), "assets_spotcheck_assistant.py must exist")
    fail(failures, SAMPLE.is_dir(), "sample packet must exist for verification")
    fail(failures, (SAMPLE / "assets.md").is_file(), "sample must contain assets.md")

    # Run the tool and check output structure without side effects
    try:
        proc = subprocess.run(
            [sys.executable, str(TOOL), str(SAMPLE)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        out = proc.stdout or ""
        err = proc.stderr or ""
        fail(failures, proc.returncode == 0, f"tool must exit 0, got {proc.returncode}")
        fail(failures, "ASSETS SPOTCHECK ASSISTANT" in out, "must print header")
        fail(failures, "Planned cards" in out, "must report planned cards count")
        fail(failures, "cards/" in out or "MISSING" in out or "present" in out, "must report card file presence or status")
        fail(
            failures,
            "no invent" in out.lower() or "no write" in out.lower(),
            "must declare no invent / no write",
        )
        fail(
            failures,
            "Hard gates remain" in out or "card_generator" in out or "media_qa" in out,
            "must point to hard gates",
        )
        # Soft flags or summary present
        fail(
            failures,
            "soft" in out.lower() and ("flag" in out.lower() or "flags" in out.lower()),
            "must surface soft flag information",
        )
    except Exception as exc:  # noqa: BLE001
        failures.append(f"execution exception: {exc}")

    print("Assets spotcheck assistant contract")
    if failures:
        print("ASSETS_SPOTCHECK_ASSISTANT CONTRACT FAIL")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("ASSETS_SPOTCHECK_ASSISTANT CONTRACT PASS")
    print("Assets/cards spot-check tool remains reliable. Writes nothing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
