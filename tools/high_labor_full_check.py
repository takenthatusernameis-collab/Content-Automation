#!/usr/bin/env python3
"""Soft combined full check for the four highest recurring labor stages.

Inspects presence and simple signals for script, research, narration, and assembly.
Prints a unified status summary plus the single highest-leverage next tool.

Soft only: no invented content or media; no writes; no generation; no API.
Reduces sequential multi-tool inspection labor on the stages that still cost the most minutes
(compounding for every future packet). Complements high_labor_priority_actions.py (ranked list)
and the individual stage full checks / priority tools.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# Soft midpoints from labor_reduction_map.md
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
        description="Soft combined full check for highest recurring labor stages (no invent, no write)."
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

    print("HIGH-LABOR FULL CHECK (soft; script / research / narration / assembly)")
    print(f"Packet: {packet}")
    print("Unified status for the four highest recurring labor stages.")
    print("Soft signals only. No invented content or media.")
    print("=" * 76)
    print()

    status: list[tuple[float, str, str, str]] = []  # mins, stage, signal, next

    # Script
    script_ok = has("script.md") or has("draft.md")
    script_words = 0
    if script_ok:
        p = packet / ("script.md" if has("script.md") else "draft.md")
        script_words = count_words(p.read_text(encoding="utf-8", errors="replace"))
    script_signal = f"present (~{script_words} words)" if script_ok else "missing"
    status.append((STAGE_MINUTES["script"], "script", script_signal, STAGE_NEXT["script"]))

    # Research
    research_ok = has("research.md") or has("sources.md") or has("claims.md")
    research_signal = "present" if research_ok else "missing"
    status.append((STAGE_MINUTES["research"], "research", research_signal, STAGE_NEXT["research"]))

    # Narration
    narration_ok = has_dir("vo")
    narration_signal = "vo/ present" if narration_ok else "vo/ missing or empty"
    status.append((STAGE_MINUTES["narration"], "narration", narration_signal, STAGE_NEXT["narration"]))

    # Assembly
    assembly_ok = (packet / "export" / "master.mp4").is_file()
    assembly_signal = "export/master.mp4 present" if assembly_ok else "export/master missing"
    status.append((STAGE_MINUTES["assembly"], "assembly", assembly_signal, STAGE_NEXT["assembly"]))

    status.sort(key=lambda x: -x[0])

    print("## STAGE STATUS (highest minutes first)")
    incomplete_mins = 0.0
    highest_incomplete = None
    for mins, stage, signal, next_tool in status:
        complete = "missing" not in signal.lower() and "empty" not in signal.lower()
        mark = "OK" if complete else "INCOMPLETE"
        print(f"- {stage} (~{mins:.1f} min) [{mark}]: {signal}")
        if not complete:
            incomplete_mins += mins
            if highest_incomplete is None:
                highest_incomplete = (stage, next_tool)

    print()
    print(f"Approximate remaining high-labor minutes: ~{incomplete_mins:.1f}")
    print()
    if highest_incomplete:
        stage, tool = highest_incomplete
        print("## HIGHEST-LEVERAGE NEXT")
        print(f"- {stage}: {tool} {packet}")
    else:
        print("## HIGHEST-LEVERAGE NEXT")
        print(f"- All four high-labor stages show presence signals.")
        print(f"  next: python3 tools/packet_priority_actions.py {packet}")
        print(f"  or: python3 tools/high_labor_priority_actions.py {packet}")

    print()
    print("## NOTES")
    print("- Soft only. Run individual priority tools or full checks for detail.")
    print("- Primary remaining human gate: python3 tools/oauth_complete_guide.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
