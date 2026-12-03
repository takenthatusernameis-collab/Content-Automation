#!/usr/bin/env python3
"""Print the production stage with the highest estimated remaining human minutes.

Parses the table in docs/labor_reduction_map.md and surfaces the top stage
so agents can target the largest recurring labor reduction without credentials.
Soft informational only. Does not invent content or modify files.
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
        print("highest_labor_stage: labor_reduction_map.md missing")
        return 1
    text = MAP.read_text(encoding="utf-8")
    stages = []
    for m in ROW_RE.finditer(text):
        stage, mins, state, notes = m.groups()
        stage = stage.strip()
        if stage.lower() in ("stage", "---") or not stage or stage.startswith("**"):
            continue
        mid = parse_minutes(mins)
        if mid > 0:
            stages.append((mid, stage, mins.strip(), state.strip(), notes.strip()[:80]))
    if not stages:
        print("No stages with positive minutes found.")
        return 0
    stages.sort(reverse=True)
    top_mid, top_stage, top_mins, top_state, top_notes = stages[0]
    print("HIGHEST REMAINING LABOR STAGE (from labor_reduction_map.md)")
    print(f"Stage: {top_stage}")
    print(f"Est. human min: {top_mins} (midpoint ~{top_mid:.1f})")
    print(f"Automation state: {top_state}")
    print(f"Notes excerpt: {top_notes}")
    print()
    print("Suggestion: Prefer a small reusable tool or prompt improvement that")
    print(f"reduces recurring human minutes in '{top_stage}' across future packets.")
    print("Avoid further status-tool polish while STALL_OAUTH_IDLE persists.")
    print("Primary remaining gate is still the human OAuth step.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
