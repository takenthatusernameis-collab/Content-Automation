#!/usr/bin/env python3
"""Print only the missing concrete-element gaps with mechanism-grounded checklist items.

Reads draft.md or script.md, computes the same soft concrete flags as
script_labor_action_plan.py / script_concrete_elements_scan.py, then for each
missing flag prints the exact non-invented expansion checklist elements from
expansion_checklists.checklist_for so the human or agent can focus solely on
the gaps that matter for originality.

Soft only; no invented lines, no file writes, no secrets.
Reduces free-form originality work on the highest-labor script stages by
turning the flag list into a ready checklist.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    from expansion_checklists import checklist_for
    from idea_utils import extract as extract_idea
    from phrase_utils import spoken_words
except ImportError:
    # Fallbacks for isolated run
    def checklist_for(heading: str, mech: str) -> list[str]:
        return [f"Concrete element for {heading} using {mech or 'mechanism'}"]
    def extract_idea(text: str):
        return "", "", ""
    def spoken_words(text: str) -> str:
        return text

# Same patterns as the integrated scan (keep in sync conceptually)
EXAMPLE_PATTERNS = (r"\bfor example\b", r"\bfor instance\b", r"\bworked example\b", r"\bsay you\b", r"\bimagine you\b", r"\bthe next morning\b")
DISTINCTION_PATTERNS = (r"\binstead of\b", r"\brather than\b", r"\bvs\.?\b", r"\bversus\b", r"\bnot the\b", r"\bdifferent from\b")
FAILURE_PATTERNS = (r"\bfailure\b", r"\bwhen (it|this|the) (is )?missing\b", r"\bwhat repeats\b", r"\bstall starts\b", r"\bdelay starts\b", r"\bthe list stays\b")
TEST_PATTERNS = (r"\boperational (check|test)\b", r"\bsame day\b", r"\bwhat success looks like\b", r"\btrack the next day\b", r"\bunder two minutes\b")
LOCATION_PATTERNS = (r"\btop of (the )?(list|document|page)\b", r"\bnote app\b", r"\bsticky\b", r"\bfile or note\b", r"\bdevice you already\b")
NUMBER_PATTERNS = (r"\b\d+\s*(minute|min|second|hour)\b", r"\b\d+\s*(word|words)\b", r"\b\d+%\b")

FLAG_TO_KIND = {
    "missing_worked_example": "beat",
    "missing_distinction": "beat",
    "missing_failure_mode": "failure",
    "missing_operational_test": "test",
    "missing_specific_location": "place",
    "missing_number_or_time": "beat",
}

def _count(patterns, text: str) -> int:
    return sum(len(re.findall(p, text, flags=re.I)) for p in patterns)

def concrete_flags(body: str) -> list[str]:
    low = body.lower()
    flags = []
    if _count(EXAMPLE_PATTERNS, low) < 1:
        flags.append("missing_worked_example")
    if _count(DISTINCTION_PATTERNS, low) < 1:
        flags.append("missing_distinction")
    if _count(FAILURE_PATTERNS, low) < 1:
        flags.append("missing_failure_mode")
    if _count(TEST_PATTERNS, low) < 1:
        flags.append("missing_operational_test")
    if _count(LOCATION_PATTERNS, low) < 1:
        flags.append("missing_specific_location")
    if _count(NUMBER_PATTERNS, low) < 1:
        flags.append("missing_number_or_time")
    return flags

def main() -> int:
    parser = argparse.ArgumentParser(description="Missing concrete gaps + ready checklist (soft, no invent)")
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
    flags = concrete_flags(body)

    mech = "the written default"
    idea_path = packet / "idea.md"
    if idea_path.is_file():
        try:
            mech, _, _ = extract_idea(idea_path.read_text(encoding="utf-8", errors="replace"))
            mech = mech or "the written default"
        except Exception:
            pass

    print("CONCRETE GAP FILLER (missing originality signals + ready checklist; soft only)")
    print(f"Packet: {packet}")
    print(f"Source: {source}")
    print(f"Mechanism: {mech[:100]}")
    print("Soft only; no invented lines, no write. Use the printed items as expansion guidance.")
    print("=" * 76)
    print()

    if not flags:
        print("No missing concrete flags. Focus on mechanism grounding, anti-slop, and word bands.")
        print()
        print("Recommended: python3 tools/script_labor_action_plan.py", packet)
        return 0

    print("## MISSING FLAGS")
    print("- Soft flags:", ", ".join(flags))
    print()
    print("## READY CHECKLIST ITEMS (mechanism-grounded; copy and adapt)")
    for flag in flags:
        kind = FLAG_TO_KIND.get(flag, "beat")
        heading = {"failure": "Beat 4 — Failure mode", "test": "Beat 3 — Operational test", "place": "Beat 2 — Cue / place"}.get(kind, "Beat 1 — Install")
        items = checklist_for(heading, mech)
        print(f"### {flag}")
        for item in items:
            print(f"- {item}")
        print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- full plan: python3 tools/script_labor_action_plan.py {p}")
    print(f"- per-beat: python3 tools/draft_beat_expansion_starter.py {p}")
    print()
    print("These items reduce free-form gap filling on the highest-labor stage.")
    print("Primary remaining step remains human OAuth while STALL_OAUTH_IDLE.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
