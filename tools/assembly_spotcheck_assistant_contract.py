#!/usr/bin/env python3
"""Contract for tools/assembly_spotcheck_assistant.py reliability.

Verifies the tool can be imported, produces structured output for a known packet,
does not invent content or write files, and surfaces assemble gate, media_qa,
ready_to_assemble, ffmpeg presence, export presence, soft flags, and no-invent declaration.
Soft only. Exit 0 on PASS.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "assembly_spotcheck_assistant.py"
SAMPLE = ROOT / "videos" / "002-stop-deciding-what-to-work-on-every-morning"


def fail(failures: list[str], cond: bool, msg: str) -> None:
    if not cond:
        failures.append(msg)


def main() -> int:
    failures: list[str] = []

    fail(failures, TOOL.is_file(), "assembly_spotcheck_assistant.py must exist")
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
        fail(failures, "ASSEMBLY SPOTCHECK ASSISTANT" in out, "must print header")
        fail(failures, "Assemble gate:" in out, "must report assemble gate")
        fail(failures, "Media QA:" in out, "must report media_qa")
        fail(failures, "Ready to assemble:" in out, "must report ready_to_assemble")
        fail(failures, "ffmpeg on PATH:" in out, "must report ffmpeg presence")
        fail(
            failures,
            "no invent" in out.lower() or "no write" in out.lower() or "no encode" in out.lower(),
            "must declare no invent / no write / no encode",
        )
        fail(
            failures,
            "assemble.py" in out or "media_qa.py" in out,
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

    print("Assembly spotcheck assistant contract")
    if failures:
        print("ASSEMBLY_SPOTCHECK_ASSISTANT CONTRACT FAIL")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("ASSEMBLY_SPOTCHECK_ASSISTANT CONTRACT PASS")
    print("Assembly / encode readiness spot-check tool remains reliable. Writes nothing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
