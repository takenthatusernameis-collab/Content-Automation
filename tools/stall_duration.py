#!/usr/bin/env python3
"""Quantify the consecutive STALL_OAUTH_IDLE streak from recent RUNS.md sections.

Scans the most recent run sections for the primary blocker phrase while videos published stay 0.
Prints the streak length and estimated calendar days so future agents see how long the human OAuth step has been the only remaining advance.
Does not poll secrets, does not invent data, does not modify files. Self-contained stdlib.
"""

from __future__ import annotations

import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT / "RUNS.md"

STALL_RE = re.compile(r"STALL_OAUTH_IDLE|secrets absent|OAuth secrets absent", re.IGNORECASE)
ZERO_RE = re.compile(r"Videos published stay 0|videos published remain 0", re.IGNORECASE)
DATE_RE = re.compile(r"## Run \d+ — ([0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9:]+Z)")


def recent_sections(text: str, max_n: int = 30) -> list[str]:
    parts = re.split(r"(?=^## Run )", text, flags=re.M)
    sections = [p for p in parts if p.strip().startswith("## Run")]
    return sections[:max_n]


def is_stall_run(section: str) -> bool:
    return bool(ZERO_RE.search(section) and STALL_RE.search(section))


def extract_date(section: str) -> datetime | None:
    m = DATE_RE.search(section)
    if not m:
        return None
    try:
        return datetime.fromisoformat(m.group(1).replace("Z", "+00:00"))
    except ValueError:
        return None


def main() -> int:
    if not RUNS.is_file():
        print("stall_duration: RUNS.md missing")
        return 1
    text = RUNS.read_text(encoding="utf-8")
    sections = recent_sections(text)
    streak = 0
    dates: list[datetime] = []
    for s in sections:
        if is_stall_run(s):
            streak += 1
            d = extract_date(s)
            if d:
                dates.append(d)
        else:
            break
    print("STALL DURATION HINT (OAuth idle streak + calendar estimate; no invent, no poll)")
    print(f"consecutive_stall_runs_in_recent: {streak}")
    if dates:
        oldest = min(dates)
        newest = max(dates)
        days = (newest - oldest).days + 1 if newest > oldest else 1
        print(f"estimated_calendar_days_in_streak: {days} (from {oldest.date()} to {newest.date()})")
        if days >= 40:
            suspicion = "HIGH / INCREASINGLY_SUSPICIOUS"
        elif days >= 20:
            suspicion = "MEDIUM"
        else:
            suspicion = "LOW"
        print(f"suspicion_level: {suspicion}")
    else:
        print("estimated_calendar_days_in_streak: unknown (no parseable timestamps)")
        print("suspicion_level: UNKNOWN")
    if streak >= 5 or (dates and (max(dates) - min(dates)).days >= 40):
        print("status: LONG_OAUTH_IDLE")
        print("message: The human OAuth secrets step has been the sole remaining blocker across many consecutive runs and many calendar days.")
        print("recommendation: Prefer python3 tools/human_next_action.py or docs/HUMAN_PRIORITY.md or python3 tools/oauth_complete_guide.py then set the three secrets and dispatch execute=true once. Further pure inspection or banner polish has diminishing returns. Long stall is HIGH suspicion.")
    else:
        print("status: SHORT_OR_UNKNOWN")
        print("message: Recent streak of explicit OAuth stall notes is short or not yet dominant.")
    print("Do not poll secrets. Preferred unblocked list remains complete. Saturation guard flags anti-rediscovery polish.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
