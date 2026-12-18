#!/usr/bin/env python3
"""Soft scan for concrete elements that support originality and reduce free-form quality review.

Looks for presence of worked-example language, distinctions, failure-mode scenes,
operational tests, and specific locations/numbers in draft.md or script.md.
Does not invent content, rewrite files, or call YouTube. Soft informational only.

Reduces recurring human minutes on Script draft + originality / Script final by
replacing open-ended "is this concrete enough?" inspection with a short prioritized
flag list that compounds across every future packet.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    from phrase_utils import extract_sections, spoken_words
except ImportError:
    def extract_sections(text: str):
        sections = []
        parts = re.split(r"^##[ \t]+", text.replace("\r\n", "\n"), flags=re.M)
        for part in parts[1:]:
            lines = part.splitlines()
            if not lines:
                continue
            title = lines[0].strip()
            body = "\n".join(lines[1:])
            words_m = re.search(r"^WORDS:\s*\n(.*?)(?=^VISUAL:|^##|\Z)", body, re.M | re.S)
            spoken = (words_m.group(1).strip() if words_m else body)
            sections.append({"title": title, "spoken": spoken})
        return sections

    def spoken_words(text: str) -> str:
        return text


EXAMPLE_PATTERNS = (
    r"\bfor example\b",
    r"\bfor instance\b",
    r"\bworked example\b",
    r"\bsay you\b",
    r"\bimagine you\b",
    r"\bthe next morning\b",
)
DISTINCTION_PATTERNS = (
    r"\binstead of\b",
    r"\brather than\b",
    r"\bvs\.?\b",
    r"\bversus\b",
    r"\bnot the\b",
    r"\bdifferent from\b",
)
FAILURE_PATTERNS = (
    r"\bfailure\b",
    r"\bwhen (it|this|the) (is )?missing\b",
    r"\bwhat repeats\b",
    r"\bstall starts\b",
    r"\bdelay starts\b",
    r"\bthe list stays\b",
)
TEST_PATTERNS = (
    r"\boperational (check|test)\b",
    r"\bsame day\b",
    r"\bwhat success looks like\b",
    r"\btrack the next day\b",
    r"\bunder two minutes\b",
)
LOCATION_PATTERNS = (
    r"\btop of (the )?(list|document|page)\b",
    r"\bnote app\b",
    r"\bsticky\b",
    r"\bfile or note\b",
    r"\bdevice you already\b",
)
NUMBER_PATTERNS = (
    r"\b\d+\s*(minute|min|second|hour)\b",
    r"\b\d+\s*(word|words)\b",
    r"\b\d+%\b",
)


def _count(patterns: tuple[str, ...], text: str) -> int:
    total = 0
    for p in patterns:
        total += len(re.findall(p, text, flags=re.I))
    return total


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
    low = body.lower()

    print("SCRIPT CONCRETE ELEMENTS SCAN (soft flags for originality / quality; no invent)")
    print(f"Packet: {packet}")
    print(f"Source: {source}")
    print("Looks for worked examples, distinctions, failure modes, operational tests, specific locations, and numbers.")
    print("Soft only; no invent, no write. Complements script_labor_action_plan.py and expansion checklists.")
    print("=" * 76)
    print()

    counts = {
        "worked_examples": _count(EXAMPLE_PATTERNS, low),
        "distinctions": _count(DISTINCTION_PATTERNS, low),
        "failure_modes": _count(FAILURE_PATTERNS, low),
        "operational_tests": _count(TEST_PATTERNS, low),
        "specific_locations": _count(LOCATION_PATTERNS, low),
        "numbers_times": _count(NUMBER_PATTERNS, low),
    }

    print("## COUNTS")
    for name, c in counts.items():
        print(f"- {name}: {c}")
    print()

    flags = []
    if counts["worked_examples"] < 1:
        flags.append("missing_worked_example")
    if counts["distinctions"] < 1:
        flags.append("missing_distinction")
    if counts["failure_modes"] < 1:
        flags.append("missing_failure_mode")
    if counts["operational_tests"] < 1:
        flags.append("missing_operational_test")
    if counts["specific_locations"] < 1:
        flags.append("missing_specific_location")
    if counts["numbers_times"] < 1:
        flags.append("missing_number_or_time")

    print(f"Soft flags: {', '.join(flags) if flags else 'none'}")
    print()

    print("## PRIORITIZED ACTIONS (highest impact first; soft only)")
    if not flags:
        print("- Concrete-element signals look present. Focus on mechanism grounding and anti-slop.")
    else:
        if "missing_worked_example" in flags:
            print("- Add at least one concrete worked example or scene ("for example", next-morning scene).")
        if "missing_distinction" in flags:
            print("- Add a distinction ("instead of", "rather than", "not the surface feeling").")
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
    print(f"- per-beat checklist: python3 tools/draft_beat_expansion_starter.py {p}")
    print(f"- quality coach: python3 tools/quality_revision_coach.py {p}")
    print()
    print("These flags reduce free-form originality inspection. Soft only. Prefer concrete checklist elements from expansion_checklists.py.")
    print("Primary remaining step remains human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
