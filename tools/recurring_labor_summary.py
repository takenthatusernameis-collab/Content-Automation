#!/usr/bin/env python3
"""Print the top recurring production stages by estimated remaining human minutes.

Parses docs/labor_reduction_map.md, ignores the one-time OAuth row, and surfaces
the three highest midpoint stages so agents can target compounding reductions
without credentials or status polish. Soft informational only.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAP = ROOT / "docs" / "labor_reduction_map.md"

ROW_RE = re.compile(
    r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|",
    re.M,
)


def parse_minutes(text: str) -> float:
    """Return midpoint of a range like '6–18' or '0–5' or single number."""
    text = text.strip()
    if not text or text.startswith("**"):
        return 0.0
    nums = re.findall(r"(\d+(?:\.\d+)?)", text.replace("–", "-"))
    if not nums:
        return 0.0
    if len(nums) == 1:
        return float(nums[0])
    return (float(nums[0]) + float(nums[-1])) / 2


def main() -> int:
    if not MAP.is_file():
        print("recurring_labor_summary: labor_reduction_map.md missing")
        return 1
    text = MAP.read_text(encoding="utf-8")
    stages = []
    for m in ROW_RE.finditer(text):
        stage, mins, state, notes = m.groups()
        stage = stage.strip()
        if stage.lower() in ("stage", "---") or not stage or stage.startswith("**"):
            continue
        if "oauth" in stage.lower():
            continue  # one-time; not recurring per video
        mid = parse_minutes(mins)
        if mid > 0:
            stages.append((mid, stage, mins.strip(), state.strip(), notes.strip()[:70]))
    if not stages:
        print("No recurring stages with positive minutes found.")
        return 0
    stages.sort(reverse=True)
    print("TOP RECURRING LABOR STAGES (labor_reduction_map.md; OAuth excluded)")
    print("These are the highest-impact targets for compounding reductions across future videos.")
    print()
    for i, (mid, stage, mins, state, notes) in enumerate(stages[:3], 1):
        print(f"{i}. {stage}")
        print(f"   Est. human min: {mins} (midpoint ~{mid:.1f})")
        print(f"   State: {state}")
        print(f"   Notes: {notes}")
        print()
    print("Suggestion: Prefer a small reusable improvement that reduces minutes in one of the top stages.")
    print("Primary remaining gate is still the human OAuth step (one-time).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
