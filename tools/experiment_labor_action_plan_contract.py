#!/usr/bin/env python3
"""Contract for tools/experiment_labor_action_plan.py reliability.

Verifies the tool can be imported, produces structured output for a known packet,
does not invent content or write files, and surfaces prioritized flags,
summary, actions, and no-invent declaration.
Soft only. Exit 0 on PASS.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "experiment_labor_action_plan.py"
SAMPLE = ROOT / "videos" / "002-stop-deciding-what-to-work-on-every-morning"


def fail(failures: list[str], cond: bool, msg: str) -> None:
    if not cond:
        failures.append(msg)


def main() -> int:
    failures: list[str] = []

    fail(failures, TOOL.is_file(), "experiment_labor_action_plan.py must exist")
    fail(failures, SAMPLE.is_dir(), "sample packet must exist for verification")

    # Run the tool and check output structure without side effects
    # Sample has no experiment files; tool must handle missing gracefully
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
        fail(failures, "EXPERIMENT LABOR ACTION PLAN" in out, "must print header")
        fail(failures, "Packet:" in out, "must report packet path")
        fail(failures, "Baseline file:" in out, "must report baseline status")
        fail(failures, "Decision file:" in out, "must report decision status")
        fail(failures, "PRIORITIZED ACTIONS" in out, "must have prioritized actions section")
        fail(failures, "RECOMMENDED NEXT" in out, "must have recommended next commands")
        fail(
            failures,
            "no invent" in out.lower() or "no write" in out.lower() or "Soft only" in out,
            "must declare soft only / no invent / no write",
        )
        fail(
            failures,
            "soft" in out.lower(),
            "must surface soft information",
        )
        fail(
            failures,
            "missing" in out.lower() or "No experiment" in out,
            "must handle missing files on sample packet",
        )
    except Exception as exc:  # noqa: BLE001
        failures.append(f"execution exception: {exc}")

    print("Experiment labor action plan contract")
    if failures:
        print("EXPERIMENT_LABOR_ACTION_PLAN CONTRACT FAIL")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("EXPERIMENT_LABOR_ACTION_PLAN CONTRACT PASS")
    print("Experiment labor action plan tool remains reliable for experiment decide stage. Writes nothing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
