#!/usr/bin/env python3
"""Soft scan for concrete elements that support originality and reduce free-form quality review.

Looks for presence of worked-example language, distinctions, failure-mode scenes,
operational tests, and specific locations/numbers in draft.md or script.md.
Uses the shared concrete_elements module so patterns stay in one place.

Does not invent content, rewrite files, or call YouTube. Soft informational only.

Reduces recurring human minutes on Script draft + originality / Script final by
replacing open-ended "is this concrete enough?" inspection with a short prioritized
flag list that compounds across every future packet.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    from phrase_utils import spoken_words
    from concrete_elements import concrete_counts_and_flags
except ImportError:
    def spoken_words(text: str) -> str:
        return text
    def concrete_counts_and_flags(body: str):
        return {}, ["missing_worked_example"]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft scan for concrete elements supporting script originality (no invent)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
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

    print("SCRIPT CONCRETE ELEMENTS SCAN (soft flags for originality / quality; no invent)")
    print(f"Packet: {packet}")
    print(f"Source: {source}")
    print("Looks for worked examples, distinctions, failure modes, operational tests, specific locations, and numbers.")
    print("Soft only; no invent, no write. Complements script_labor_action_plan.py and expansion checklists.")
    print("Patterns sourced from shared concrete_elements.py.")
    print("=" * 76)
    print()

    counts, flags = concrete_counts_and_flags(body)

    print("## COUNTS")
    for name, c in counts.items():
        print(f"- {name}: {c}")
    print()

    print(f"Soft flags: {', '.join(flags) if flags else 'none'}")
    print()

    print("## PRIORITIZED ACTIONS (highest impact first; soft only)")
    if not flags:
        print("- Concrete-element signals look present. Focus on mechanism grounding and anti-slop.")
    else:
        if "missing_worked_example" in flags:
            print("- Add at least one concrete worked example or scene (for example, next-morning scene).")
        if "missing_distinction" in flags:
            print("- Add a distinction (instead of, rather than, not the surface feeling).")
        if "missing_failure_mode" in flags:
            print("- Add a short failure-mode scene (what repeats when the mechanism is missing).")
        if "missing_operational_test" in flags:
            print("- Add an operational check or same-day test the viewer can run.")
        if "missing_specific_location" in flags:
            print("- Name a specific location the viewer already uses (top of list, note app, sticky).")
        if "missing_number_or_time" in flags:
            print("- Include at least one concrete number or time bound (under two minutes, etc.).")
    print()

    print("## RECOMMENDED NEXT (copy-paste ready)")
    p = str(packet)
    print(f"- full script plan: python3 tools/script_labor_action_plan.py {p}")
    print(f"- gap filler: python3 tools/concrete_gap_filler.py {p}")
    print(f"- per-beat checklist: python3 tools/draft_beat_expansion_starter.py {p}")
    print(f"- quality coach: python3 tools/quality_revision_coach.py {p}")
    print()
    print("These flags reduce free-form originality inspection. Soft only. Prefer concrete checklist elements from expansion_checklists.py.")
    print("Primary remaining step remains human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
