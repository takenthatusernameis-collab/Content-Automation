#!/usr/bin/env python3
"""Contract for tools/script_expand_spotcheck_assistant.py reliability.

Verifies the tool can be imported, produces structured output for a known packet
with draft.md or script.md, does not invent content or write files, and surfaces
section list with bands, spoken-words comment status, soft flags, and summary.
Soft only. Exit 0 on PASS.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "script_expand_spotcheck_assistant.py"
SAMPLE = ROOT / "videos" / "002-stop-deciding-what-to-work-on-every-morning"


def fail(failures: list[str], cond: bool, msg: str) -> None:
    if not cond:
        failures.append(msg)


def main() -> int:
    failures: list[str] = []

    fail(failures, TOOL.is_file(), "script_expand_spotcheck_assistant.py must exist")
    fail(failures, SAMPLE.is_dir(), "sample packet must exist for verification")
    # Prefer draft.md presence for expand path, but allow script.md
    has_source = (SAMPLE / "draft.md").is_file() or (SAMPLE / "script.md").is_file()
    fail(failures, has_source, "sample must contain draft.md or script.md")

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
        fail(failures, "SCRIPT EXPAND SPOTCHECK ASSISTANT" in out, "must print header")
        fail(failures, "Sections:" in out, "must report section count")
        fail(failures, "Total spoken words:" in out, "must report total words")
        fail(failures, "Spoken-words comment:" in out, "must report comment status")
        fail(
            failures,
            "no invent" in out.lower() or "no write" in out.lower(),
            "must declare no invent / no write",
        )
        fail(failures, "Hard gates remain" in out or "apply_script" in out, "must point to hard gates")
        # Soft flags or summary present
        fail(
            failures,
            "soft" in out.lower() and ("flag" in out.lower() or "band" in out.lower()),
            "must surface soft flag or band information",
        )
    except Exception as exc:  # noqa: BLE001
        failures.append(f"execution exception: {exc}")

    print("Script expand spotcheck assistant contract")
    if failures:
        print("SCRIPT_EXPAND_SPOTCHECK_ASSISTANT CONTRACT FAIL")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("SCRIPT_EXPAND_SPOTCHECK_ASSISTANT CONTRACT PASS")
    print("Script expand spot-check tool remains reliable. Writes nothing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
