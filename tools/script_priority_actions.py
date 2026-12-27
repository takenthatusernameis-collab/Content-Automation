#!/usr/bin/env python3
"""Prioritized script-stage action list that aggregates soft signals.

Reads draft.md or script.md, computes word counts per section (soft),
concrete-element flags, and simple claim coverage proxy.
Outputs a ranked list of the top 3–5 highest-leverage next actions
with the exact tool command to run.

Soft only: no invented prose, no writes, no API, no secrets.
Reduces decision labor on the highest recurring script stage (6–18 min)
by collapsing multiple sequential scans into one prioritized package.
Complements script_one_stop_guide.py, script_concrete_elements_scan.py,
and script_labor_action_plan.py.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    from concrete_elements import concrete_counts_and_flags
    from phrase_utils import spoken_words
except ImportError:
    def spoken_words(text: str) -> str:
        return re.sub(r"[^\w\s'-]", " ", text or "")

    def concrete_counts_and_flags(body: str):
        return {}, ["missing_worked_example"]


TARGETS = {
    "Hook": (20, 35),
    "Problem": (140, 220),
    "Mechanism": (250, 380),
    "Evidence / Example": (280, 420),
    "Failure / edge": (140, 220),
    "Payoff": (90, 160),
    "Close": (40, 90),
}


def section_word_counts(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    current = None
    buf: list[str] = []
    for line in text.splitlines():
        m = re.match(r"^##\s+(.+)$", line.strip())
        if m:
            if current and buf:
                counts[current] = len(spoken_words("\n".join(buf)).split())
            current = m.group(1).strip()
            buf = []
        elif current:
            buf.append(line)
    if current and buf:
        counts[current] = len(spoken_words("\n".join(buf)).split())
    return counts


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prioritized soft action list for the script stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    path = packet / "draft.md"
    source = "draft.md"
    if not path.is_file():
        path = packet / "script.md"
        source = "script.md"
    if not path.is_file():
        print(f"No draft.md or script.md in {packet}")
        return 1

    text = path.read_text(encoding="utf-8", errors="replace")
    body = spoken_words(text)
    counts, flags = concrete_counts_and_flags(body)
    sec_counts = section_word_counts(text)

    print("SCRIPT PRIORITY ACTIONS (soft ranked list; no invented prose)")
    print(f"Packet: {packet}")
    print(f"Source: {source}")
    print("Aggregates concrete-element flags + section length vs targets.")
    print("Reduces sequential scan + decision labor on the script stage.")
    print("=" * 76)
    print()

    actions: list[tuple[int, str, str]] = []  # (priority, description, tool)

    # Concrete flags (higher priority if missing key originality signals)
    if "missing_worked_example" in flags:
        actions.append((90, "Add at least one concrete worked example or next-morning scene", "python3 tools/concrete_gap_filler.py"))
    if "missing_operational_test" in flags:
        actions.append((80, "Add an operational same-day test the viewer can run", "python3 tools/draft_beat_expansion_starter.py"))
    if "missing_failure_mode" in flags:
        actions.append((70, "Add a short failure-mode scene (what repeats without the mechanism)", "python3 tools/script_claim_expander.py"))
    if "missing_number_or_time" in flags:
        actions.append((60, "Include at least one concrete number or time bound", "python3 tools/script_concrete_elements_scan.py"))

    # Section length gaps
    for section, (lo, hi) in TARGETS.items():
        actual = sec_counts.get(section, 0)
        if actual < lo * 0.6:
            actions.append((50 - len(actions), f"Expand {section} (currently ~{actual} words; target {lo}–{hi})", "python3 tools/script_section_expansion_guide.py"))
        elif actual > hi * 1.4:
            actions.append((40, f"Trim or split {section} (currently ~{actual} words; target {lo}–{hi})", "python3 tools/script_balance_preview.py"))

    # Sort by priority descending, take top 5
    actions.sort(key=lambda x: -x[0])
    top = actions[:5]

    print("## TOP PRIORITY ACTIONS (highest leverage first)")
    if not top:
        print("- No major soft flags. Focus on mechanism grounding, anti-slop, and human review.")
        print(f"  next: python3 tools/script_labor_action_plan.py {packet}")
    else:
        for i, (_, desc, tool) in enumerate(top, 1):
            print(f"{i}. {desc}")
            print(f"   next: {tool} {packet}")
    print()

    print("## RECOMMENDED FULL PATH")
    print(f"- one-stop starter: python3 tools/script_one_stop_guide.py {packet}")
    print(f"- concrete scan: python3 tools/script_concrete_elements_scan.py {packet}")
    print(f"- full plan: python3 tools/script_labor_action_plan.py {packet}")
    print()
    print("Soft only. Do not invent prose. Primary remaining human gate remains OAuth secrets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
