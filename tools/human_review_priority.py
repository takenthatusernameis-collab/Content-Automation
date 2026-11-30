#!/usr/bin/env python3
"""Estimate remaining human review minutes per stage for a packet and prioritize.

Reads packet files and applies the labor reduction map estimates, adjusting for presence
of key files and simple completeness signals. Prints a prioritized list (highest remaining
minutes first) so a human knows which stages still need attention.

Does not invent content, rewrite files, or call YouTube. Soft estimates only.
Hard gates remain elsewhere. Reduces decision overhead on what to review next.
"""

from __future__ import annotations

import argparse
from pathlib import Path

# Approximate remaining human minutes from docs/labor_reduction_map.md (midpoint of ranges, post-assistants)
STAGE_ESTIMATES = {
    "research_idea": (2, 8, "Research / idea lock"),
    "script_draft": (6, 18, "Script draft + originality"),
    "script_expand": (4, 12, "Script final / expand"),
    "metadata": (1, 3, "Metadata (title/desc/tags/chapters)"),
    "narration": (0, 40, "Narration (Selected VO)"),  # 0 for Q1 generated
    "cards": (0, 5, "Cards / visuals"),
    "captions": (3, 6, "Captions spot-check"),
    "thumbnail": (1, 3, "Thumbnail review"),
    "timeline": (1, 3, "Timeline / assembly planning"),
    "assembly": (0, 0, "Assembly / encode"),
    "media_qa": (0, 0, "Media QA"),
    "studio": (1, 3, "Studio pin / end-screen"),
    "experiment": (3, 7, "Experiment decide"),
    "completeness": (0.5, 1, "Packet readiness / completeness"),
}

def has_file(packet: Path, name: str) -> bool:
    return (packet / name).is_file()

def estimate_remaining(packet: Path) -> list[tuple[str, float, str]]:
    """Return list of (stage_key, remaining_minutes, label) sorted by remaining desc."""
    results = []
    for key, (low, high, label) in STAGE_ESTIMATES.items():
        mid = (low + high) / 2.0
        # Simple presence-based reduction (not a full scan)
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
        # Narration/cards/assembly/media_qa already near zero for prepared packets
        remaining = max(0.0, mid * (1.0 - present_bonus))
        results.append((key, remaining, label))
    results.sort(key=lambda x: -x[1])
    return results

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prioritize remaining human review minutes for a packet (estimates only)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}")
        return 1

    print("HUMAN REVIEW PRIORITY ESTIMATOR (soft estimates from labor map + file presence)")
    print(f"Packet: {packet}")
    print("These are approximate remaining minutes. Run spotcheck_suite.py for structured flags.")
    print("Hard gates remain in individual scanners. Do not invent content.")
    print("=" * 70)
    print()

    prioritized = estimate_remaining(packet)
    total = sum(r for _, r, _ in prioritized)
    print(f"Estimated total remaining human review minutes: ~{total:.1f}")
    print()
    print("Prioritized stages (highest remaining first):")
    for i, (key, mins, label) in enumerate(prioritized, 1):
        if mins > 0.1:
            print(f"  {i:2d}. {label:40s} ~{mins:4.1f} min")
    print()
    print("Focus human time on the top items. After review, re-run this or the suite.")
    print("Once OAuth secrets are set and a video id exists, remaining minutes drop further.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
