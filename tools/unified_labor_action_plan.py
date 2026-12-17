#!/usr/bin/env python3
"""Run all *_labor_action_plan.py tools on a packet and print a unified prioritized summary.

Discovers every tools/*_labor_action_plan.py, executes each (short timeout),
extracts soft flags and top prioritized actions, and aggregates the highest-priority
items across stages. Prioritization now weights by estimated remaining human minutes
from the labor reduction map (higher-minute stages surface first). Also prints a soft
estimated total remaining minutes for flagged stages. Soft only; no invent,
no write, no secrets, no dispatch.
Reduces recurring inspection labor by replacing sequential manual runs with one command
that surfaces the largest remaining effort first and gives a single remaining-effort number.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
TIMEOUT = 15
SELF = Path(__file__).name

# Midpoint estimates from docs/labor_reduction_map.md (updated 2026-12-17).
# Used only for soft prioritization of actions; does not invent readiness.
STAGE_MINUTES = {
    "script": 9.0,
    "research": 6.0,
    "post_publish": 5.5,
    "caption": 4.5,
    "experiment": 5.0,
    "idea": 3.5,
    "qa": 3.5,
    "thumbnail": 2.0,
    "metadata": 2.0,
    "timeline": 2.0,
    "cards": 2.5,
    "narration": 15.0,
    "assembly": 7.5,
}


def discover_plans() -> list[Path]:
    found = sorted(TOOLS.glob("*_labor_action_plan.py"))
    return [p for p in found if p.name != SELF]


def extract_flags(output: str) -> list[str]:
    m = re.search(r"Soft flags:\s*(.+)", output)
    if not m:
        return []
    flags = m.group(1).strip()
    if flags.lower() in ("none", "none.", ""):
        return []
    return [f.strip() for f in flags.split(",") if f.strip()]


def extract_top_actions(output: str, limit: int = 3) -> list[str]:
    lines = output.splitlines()
    actions = []
    in_actions = False
    for line in lines:
        if "## PRIORITIZED ACTIONS" in line:
            in_actions = True
            continue
        if in_actions:
            if line.startswith("## ") or line.strip() == "":
                if actions:
                    break
                continue
            if line.startswith("- "):
                actions.append(line[2:].strip())
                if len(actions) >= limit:
                    break
    return actions


def run_plan(path: Path, packet: Path) -> tuple[int, str]:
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
        description="Unified soft labor action plan across all stages (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    plans = discover_plans()
    print("UNIFIED LABOR ACTION PLAN (soft aggregated priorities across stages)")
    print(f"Packet: {packet}")
    print(f"Discovered plans: {len(plans)}")
    print("Soft only; no invent, no write, no secrets, no dispatch. Hard gates remain elsewhere.")
    print("Prioritization weights stages by estimated remaining minutes (higher first).")
    print("Do not invent content or treat this summary as proof of readiness.")
    print("=" * 76)
    print()

    all_flags: dict[str, list[str]] = {}
    all_actions: list[tuple[str, str, float]] = []  # (stage, action, minutes)
    failures = []

    for path in plans:
        stage = path.name.replace("_labor_action_plan.py", "").replace("_", " ")
        code, out = run_plan(path, packet)
        if code != 0:
            failures.append(f"{path.name} (exit {code})")
            continue
        flags = extract_flags(out)
        actions = extract_top_actions(out)
        all_flags[stage] = flags
        minutes = STAGE_MINUTES.get(stage_key(stage), 1.0)
        for a in actions:
            all_actions.append((stage, a, minutes))

    print("## STAGE FLAGS")
    if not all_flags:
        print("- No plans ran successfully.")
    else:
        for stage, flags in sorted(all_flags.items()):
            flag_str = ", ".join(flags) if flags else "none"
            mins = STAGE_MINUTES.get(stage_key(stage), 0.0)
            print(f"- {stage} (~{mins:.1f} min): {flag_str}")

    print()
    print("## TOP PRIORITIZED ACTIONS (across stages, soft; higher estimated minutes first)")
    if not all_actions:
        print("- No strong soft flags detected across stages.")
    else:
        # Prefer stages that raised flags, sorted by estimated minutes descending
        flagged = [a for a in all_actions if all_flags.get(a[0])]
        pool = flagged or all_actions
        pool.sort(key=lambda x: -x[2])
        for stage, action, mins in pool[:8]:
            print(f"- [{stage} ~{mins:.1f}min] {action}")

    # Soft total remaining minutes from flagged stages only (midpoints; informational)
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
        print(f"- Some plans failed: {', '.join(failures)}. Review individually.")
    if any(all_flags.values()):
        print("- Address highest-minute stages with flags above first, then re-run this tool or stage-specific plans.")
        print(f"- Individual plans: python3 tools/<stage>_labor_action_plan.py {packet}")
    else:
        print("- Local soft flags clear across stages. Prefer the human OAuth step for publish.")
        print("  python3 tools/oauth_complete_guide.py")
        print("  or docs/HUMAN_PRIORITY.md then three secrets + single execute=true dispatch.")
    print()
    print("This unified view reduces sequential free-form inspection and surfaces largest remaining effort first.")
    print("Soft only. Do not invent media. Primary remaining step remains human OAuth while STALL_OAUTH_IDLE.")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
