#!/usr/bin/env python3
"""Run all *_full_check.py tools on a packet and print a unified prioritized summary.

Discovers every tools/*_full_check.py, executes each (short timeout),
extracts soft flags and recommended nexts, and aggregates the highest-priority
items across stages. Prioritization weights stages by estimated remaining human
minutes from the labor reduction map (higher-minute stages surface first).
Also prints a soft estimated total remaining minutes for stages with flags.
Soft only; no invent, no write, no secrets, no dispatch.
Reduces recurring inspection labor by replacing sequential full-check runs
with one command that surfaces the largest remaining effort first.
Complements unified_labor_action_plan.py (action plans) with the full-check family.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

from labor_estimates import get_action_plan_stage_minutes

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
TIMEOUT = 15
SELF = Path(__file__).name

# Midpoint estimates shared via labor_estimates. Soft prioritization only.
STAGE_MINUTES = get_action_plan_stage_minutes()


def discover_checks() -> list[Path]:
    found = sorted(TOOLS.glob("*_full_check.py"))
    return [p for p in found if p.name != SELF]


def extract_flags(output: str) -> list[str]:
    """Extract bullet flags from ## FLAGS section (or Soft flags line)."""
    flags: list[str] = []
    in_flags = False
    for line in output.splitlines():
        if "## FLAGS" in line or "Soft flags:" in line:
            in_flags = True
            if "Soft flags:" in line:
                rest = line.split(":", 1)[1].strip()
                if rest and rest.lower() not in ("none", "none.", ""):
                    flags.extend(f.strip() for f in rest.split(",") if f.strip())
            continue
        if in_flags:
            if line.startswith("## ") or (line.strip() == "" and flags):
                break
            if line.startswith("- "):
                f = line[2:].strip()
                if f and "no strong" not in f.lower() and "none" not in f.lower():
                    flags.append(f)
    return flags


def extract_recommended(output: str, limit: int = 3) -> list[str]:
    """Extract top recommended next commands from ## RECOMMENDED NEXT section."""
    recs: list[str] = []
    in_rec = False
    for line in output.splitlines():
        if "## RECOMMENDED NEXT" in line or "## RECOMMENDED" in line:
            in_rec = True
            continue
        if in_rec:
            if line.startswith("## ") or (line.strip() == "" and recs):
                break
            if line.startswith("- "):
                recs.append(line[2:].strip())
                if len(recs) >= limit:
                    break
    return recs


def run_check(path: Path, packet: Path) -> tuple[int, str]:
    try:
        proc = subprocess.run(
            [sys.executable, str(path), str(packet)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=TIMEOUT,
            check=False,
        )
        out = ((proc.stdout or "") + "\n" + (proc.stderr or "")).strip()
        return proc.returncode, out
    except subprocess.TimeoutExpired:
        return 1, f"TIMEOUT after {TIMEOUT}s"
    except Exception as exc:  # noqa: BLE001
        return 1, f"EXCEPTION {type(exc).__name__}: {exc}"


def stage_key(stage: str) -> str:
    """Normalize stage name to key used in STAGE_MINUTES."""
    s = stage.lower().strip().replace(" ", "_")
    for key in STAGE_MINUTES:
        if key in s or s in key:
            return key
    return s


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Unified soft full check across all stages (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    checks = discover_checks()
    print("UNIFIED FULL CHECK (soft aggregated flags + next actions across stages)")
    print(f"Packet: {packet}")
    print(f"Discovered full checks: {len(checks)}")
    print("Soft only; no invent, no write, no secrets, no dispatch. Hard gates remain elsewhere.")
    print("Prioritization weights stages by estimated remaining minutes (higher first).")
    print("Complements unified_labor_action_plan.py. Do not treat this summary as proof of readiness.")
    print("=" * 76)
    print()

    all_flags: dict[str, list[str]] = {}
    all_recs: list[tuple[str, str, float]] = []  # (stage, rec, minutes)
    failures = []

    for path in checks:
        stage = path.name.replace("_full_check.py", "").replace("_", " ")
        code, out = run_check(path, packet)
        if code != 0:
            failures.append(f"{path.name} (exit {code})")
            continue
        flags = extract_flags(out)
        recs = extract_recommended(out)
        all_flags[stage] = flags
        minutes = STAGE_MINUTES.get(stage_key(stage), 1.0)
        for r in recs:
            all_recs.append((stage, r, minutes))

    print("## STAGE FLAGS")
    if not all_flags:
        print("- No checks ran successfully.")
    else:
        for stage, flags in sorted(all_flags.items()):
            flag_str = ", ".join(flags) if flags else "none"
            mins = STAGE_MINUTES.get(stage_key(stage), 0.0)
            print(f"- {stage} (~{mins:.1f} min): {flag_str}")

    print()
    print("## TOP RECOMMENDED NEXT (across stages, soft; higher estimated minutes first)")
    if not all_recs:
        print("- No recommended nexts extracted.")
    else:
        # Prefer stages that raised flags, sorted by estimated minutes descending
        flagged = [r for r in all_recs if all_flags.get(r[0])]
        pool = flagged or all_recs
        pool.sort(key=lambda x: -x[2])
        seen = set()
        for stage, rec, mins in pool:
            if rec in seen:
                continue
            seen.add(rec)
            print(f"- [{stage} ~{mins:.1f}min] {rec}")
            if len(seen) >= 8:
                break

    # Soft total remaining minutes from flagged stages only
    flagged_minutes = sum(
        STAGE_MINUTES.get(stage_key(stage), 0.0)
        for stage, flags in all_flags.items()
        if flags
    )
    print()
    print("## ESTIMATED REMAINING MINUTES (soft; flagged stages only)")
    print(f"- Approximate total from stages with soft flags: ~{flagged_minutes:.1f} min")
    print("- This is a rough planning number only (sum of midpoints for flagged stages). Actual time varies. Does not invent readiness.")

    print()
    print("## RECOMMENDED NEXT")
    if failures:
        print(f"- Some checks failed: {', '.join(failures)}. Review individually.")
    if any(all_flags.values()):
        print("- Address highest-minute stages with flags above first, then re-run this tool or stage-specific full checks.")
        print(f"- Individual checks: python3 tools/<stage>_full_check.py {packet}")
    else:
        print("- Local soft flags clear across stages. Prefer the human OAuth step for publish.")
        print("  python3 tools/oauth_complete_guide.py")
        print("  or docs/HUMAN_PRIORITY.md then three secrets + single execute=true dispatch.")
    print()
    print("This unified view reduces sequential full-check inspection and surfaces largest remaining effort first.")
    print("Soft only. Do not invent media. Primary remaining step remains human OAuth while STALL_OAUTH_IDLE.")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
