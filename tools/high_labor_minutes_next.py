#!/usr/bin/env python3
"""Soft remaining-minutes estimate + single highest-leverage next for the four highest recurring labor stages.

Inspects presence signals for script, research, narration, and assembly.
Ranks incomplete stages by labor-map midpoints, sums approximate remaining minutes,
and prints only the single highest-leverage next tool command.

Soft only: no invented content or media; no writes; no generation; no API.
Reduces sequential inspection + prioritization labor on the stages that still cost the most minutes
(compounding for every future packet). Complements high_labor_full_check.py (status summary)
and high_labor_priority_actions.py (ranked list).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

STAGE_MINUTES = {
    "narration": 15.0,
    "script": 12.0,
    "assembly": 7.5,
    "research": 6.0,
}

STAGE_NEXT = {
    "script": "python3 tools/script_priority_actions.py",
    "research": "python3 tools/research_priority_actions.py",
    "narration": "python3 tools/narration_priority_actions.py",
    "assembly": "python3 tools/assembly_priority_actions.py",
}


def count_words(text: str) -> int:
    cleaned = re.sub(r"[^\w\s'-]", " ", text or "")
    return len([w for w in cleaned.split() if w.strip()])


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft remaining minutes + single next for highest labor stages (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    def has(name: str) -> bool:
        return (packet / name).is_file()

    def has_dir(name: str) -> bool:
        p = packet / name
        return p.is_dir() and any(p.iterdir())

    print("HIGH-LABOR MINUTES + NEXT (soft; four highest stages)")
    print(f"Packet: {packet}")
    print("Approximate remaining minutes on incomplete high-labor stages + single next tool.")
    print("Soft signals only. No invented content or media.")
    print("=" * 76)
    print()

    incomplete: list[tuple[float, str, str]] = []  # mins, stage, next

    # Script
    script_ok = has("script.md") or has("draft.md")
    if not script_ok:
        incomplete.append((STAGE_MINUTES["script"], "script", STAGE_NEXT["script"]))

    # Research
    research_ok = has("research.md") or has("sources.md") or has("claims.md")
    if not research_ok:
        incomplete.append((STAGE_MINUTES["research"], "research", STAGE_NEXT["research"]))

    # Narration
    narration_ok = has_dir("vo")
    if not narration_ok:
        incomplete.append((STAGE_MINUTES["narration"], "narration", STAGE_NEXT["narration"]))

    # Assembly
    assembly_ok = (packet / "export" / "master.mp4").is_file()
    if not assembly_ok:
        incomplete.append((STAGE_MINUTES["assembly"], "assembly", STAGE_NEXT["assembly"]))

    incomplete.sort(key=lambda x: -x[0])

    remaining = sum(m for m, _, _ in incomplete)
    print(f"Approximate remaining high-labor minutes: ~{remaining:.1f}")
    print()

    if incomplete:
        mins, stage, tool = incomplete[0]
        print("## HIGHEST-LEVERAGE NEXT")
        print(f"- {stage} (~{mins:.1f} min): {tool} {packet}")
        if len(incomplete) > 1:
            print()
            print("## OTHER INCOMPLETE (by minutes)")
            for m, s, t in incomplete[1:]:
                print(f"- {s} (~{m:.1f} min): {t} {packet}")
    else:
        print("## HIGHEST-LEVERAGE NEXT")
        print("- All four high-labor stages show basic presence signals.")
        print(f"  next: python3 tools/packet_priority_actions.py {packet}")
        print(f"  or: python3 tools/high_labor_full_check.py {packet}")

    print()
    print("## NOTES")
    print("- Soft only. Run high_labor_full_check.py for detailed status.")
    print("- Primary remaining human gate: python3 tools/oauth_complete_guide.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
