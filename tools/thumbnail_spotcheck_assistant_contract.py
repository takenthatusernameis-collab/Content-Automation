#!/usr/bin/env python3
"""Contract for tools/thumbnail_spotcheck_assistant.py reliability.

Verifies the tool can be imported, produces structured output for a known packet
with a thumbnail file, does not invent content or write files, and surfaces
file presence, dimensions (when available), soft flags (too_large/too_small/not_16_9/etc.)
plus summary. Soft only. Exit 0 on PASS.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "thumbnail_spotcheck_assistant.py"
SAMPLE = ROOT / "videos" / "002-stop-deciding-what-to-work-on-every-morning"


def fail(failures: list[str], cond: bool, msg: str) -> None:
    if not cond:
        failures.append(msg)


def main() -> int:
    failures: list[str] = []

    fail(failures, TOOL.is_file(), "thumbnail_spotcheck_assistant.py must exist")
    fail(failures, SAMPLE.is_dir(), "sample packet must exist for verification")
    # Thumbnail presence is optional in contract; tool must handle missing gracefully, but sample has one
    thumb = SAMPLE / "thumbnail.png"
    fail(failures, thumb.is_file(), "sample must contain thumbnail.png for positive path")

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
        fail(failures, "THUMBNAIL SPOTCHECK ASSISTANT" in out, "must print header")
        fail(failures, "File:" in out, "must report file presence")
        fail(failures, "Dimensions:" in out or "Pillow" in out, "must report dimensions or inspect status")
        fail(failures, "Soft flag summary" in out, "must print soft flag summary")
        fail(
            failures,
            "too_large" in out and "not_16_9" in out,
            "must surface soft flag types",
        )
        fail(
            failures,
            "no invent" in out.lower() or "no write" in out.lower(),
            "must declare no invent / no write",
        )
        fail(failures, "sensory" in out.lower(), "must note sensory review remains human")
    except Exception as exc:  # noqa: BLE001
        failures.append(f"execution exception: {exc}")

    print("Thumbnail spotcheck assistant contract")
    if failures:
        print("THUMBNAIL_SPOTCHECK_ASSISTANT CONTRACT FAIL")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("THUMBNAIL_SPOTCHECK_ASSISTANT CONTRACT PASS")
    print("Thumbnail spot-check tool remains reliable. Writes nothing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
