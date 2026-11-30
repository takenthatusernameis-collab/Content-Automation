#!/usr/bin/env python3
"""Single-command human review dashboard for a packet.

Combines remaining-minutes priority estimation (from labor map + file presence)
with suggested next spotcheck commands for the highest-remaining stages.
Prints a clean prioritized dashboard so a human sees what to review next
and the exact command to surface soft flags for that stage.

Does not invent content, rewrite files, or call YouTube.
Hard gates remain elsewhere. Reduces decision + invocation overhead.
"""

from __future__ import annotations

import argparse
from pathlib import Path

# Approximate remaining human minutes from docs/labor_reduction_map.md (midpoint of ranges, post-assistants)
STAGE_ESTIMATES = {
    "research_idea": (2, 8, "Research / idea lock", "research_spotcheck_assistant.py"),
    "script_draft": (6, 18, "Script draft + originality", "script_spotcheck_assistant.py"),
    "script_expand": (4, 12, "Script final / expand", "script_expand_spotcheck_assistant.py"),
    "metadata": (1, 3, "Metadata (title/desc/tags/chapters)", "metadata_spotcheck_assistant.py"),
    "narration": (0, 40, "Narration (Selected VO)", "vo_spotcheck_assistant.py"),
    "cards": (0, 5, "Cards / visuals", "assets_spotcheck_assistant.py"),
    "captions": (3, 6, "Captions spot-check", "caption_spotcheck_assistant.py"),
    "thumbnail": (1, 3, "Thumbnail review", "thumbnail_spotcheck_assistant.py"),
    "timeline": (1, 3, "Timeline / assembly planning", "timeline_spotcheck_assistant.py"),
    "assembly": (0, 0, "Assembly / encode", "assembly_spotcheck_assistant.py"),
    "media_qa": (0, 0, "Media QA", "media_qa_spotcheck_assistant.py"),
    "studio": (1, 3, "Studio pin / end-screen", "studio_pin_end_screen_spotcheck_assistant.py"),
    "experiment": (3, 7, "Experiment decide", "experiment_spotcheck_assistant.py"),
    "completeness": (0.5, 1, "Packet readiness / completeness", "packet_completeness_assistant.py"),
}

def has_file(packet: Path, name: str) -> bool:
    return (packet / name).is_file()

def estimate_remaining(packet: Path) -> list[tuple[str, float, str, str]]:
    """Return list of (stage_key, remaining_minutes, label, suggested_tool) sorted by remaining desc."""
    results = []
    for key, (low, high, label, tool) in STAGE_ESTIMATES.items():
        mid = (low + high) / 2.0
        present_bonus = 0.0
        if key == "research_idea" and has_file(packet, "idea.md") and has_file(packet, "research.md"):
            present_bonus = 0.3
        elif key == "script_draft" and has_file(packet, "script.md"):
            present_bonus = 0.4
        elif key == "script_expand" and has_file(packet, "script.md") and has_file(packet, "expand.md"):
            present_bonus = 0.4
        elif key == "metadata" and has_file(packet, "publish.md") and has_file(packet, "titles.md"):
            present_bonus = 0.5
        elif key == "captions" and has_file(packet, "captions.md"):
            present_bonus = 0.3
        elif key == "thumbnail" and has_file(packet, "thumbnail.md"):
            present_bonus = 0.4
        elif key == "completeness" and has_file(packet, "packet.md"):
            present_bonus = 0.5
        remaining = max(0.0, mid * (1.0 - present_bonus))
        results.append((key, remaining, label, tool))
    results.sort(key=lambda x: -x[1])
    return results

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prioritized human review dashboard (estimates + suggested spotcheck commands)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}")
        return 1

    print("HUMAN REVIEW DASHBOARD (priority estimates + suggested spotchecks)")
    print(f"Packet: {packet}")
    print("Estimates are soft (labor map midpoints + file presence). Run suggested tools for soft flags.")
    print("Hard gates remain in individual scanners / apply_*.py. Do not invent content.")
    print("=" * 70)
    print()

    prioritized = estimate_remaining(packet)
    total = sum(r for _, r, _, _ in prioritized)
    print(f"Estimated total remaining human review minutes: ~{total:.1f}")
    print()
    print("Prioritized stages (highest remaining first):")
    for i, (key, mins, label, tool) in enumerate(prioritized, 1):
        if mins > 0.1:
            print(f"  {i:2d}. {label:40s} ~{mins:4.1f} min")
            print(f"      suggested: python3 tools/{tool} {packet}")
    print()
    print("Or run the full suite once: python3 tools/spotcheck_suite.py", packet)
    print("Focus human time on the top items. After review, re-run this dashboard.")
    print("Once OAuth secrets are set and a video id exists, remaining minutes drop further.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
