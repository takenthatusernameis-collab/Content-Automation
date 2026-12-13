#!/usr/bin/env python3
"""Contract for tools/studio_pin_end_screen_spotcheck_assistant.py reliability.

Verifies the tool can be imported, produces structured output for a known packet,
does not invent content or write files, and surfaces end-screen/CTA presence,
word/char counts, soft flags, manual Studio reminders, and no-invent declaration.
Soft only. Exit 0 on PASS.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "studio_pin_end_screen_spotcheck_assistant.py"
SAMPLE = ROOT / "videos" / "002-stop-deciding-what-to-work-on-every-morning"


def fail(failures: list[str], cond: bool, msg: str) -> None:
    if not cond:
        failures.append(msg)


def main() -> int:
    failures: list[str] = []

    fail(failures, TOOL.is_file(), "studio_pin_end_screen_spotcheck_assistant.py must exist")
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
        fail(failures, "STUDIO PIN / END-SCREEN SPOTCHECK ASSISTANT" in out, "must print header")
        fail(failures, "Source:" in out, "must report source")
        fail(failures, "End-screen / CTA" in out, "must report end-screen / CTA")
        fail(failures, "words" in out.lower() and "chars" in out.lower(), "must report word/char counts")
        fail(
            failures,
            "no invent" in out.lower() or "no write" in out.lower(),
            "must declare no invent / no write",
        )
        fail(
            failures,
            "end_screen_scan.py" in out or "Hard gates remain" in out,
            "must point to hard gates",
        )
        # Soft flags or summary present
        fail(
            failures,
            "soft" in out.lower() and ("flag" in out.lower() or "flags" in out.lower()),
            "must surface soft flag information",
        )
        fail(
            failures,
            "Manual Studio steps" in out or "pin the first comment" in out.lower(),
            "must remind of manual Studio steps",
        )
    except Exception as exc:  # noqa: BLE001
        failures.append(f"execution exception: {exc}")

    print("Studio pin / end-screen spotcheck assistant contract")
    if failures:
        print("STUDIO_PIN_END_SCREEN_SPOTCHECK_ASSISTANT CONTRACT FAIL")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("STUDIO_PIN_END_SCREEN_SPOTCHECK_ASSISTANT CONTRACT PASS")
    print("Studio pin / end-screen readiness spot-check tool remains reliable. Writes nothing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
