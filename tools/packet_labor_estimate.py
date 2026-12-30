#!/usr/bin/env python3
"""Soft remaining human-minutes estimate for a packet.

Inspects presence of key stage artifacts and maps incomplete stages
to midpoint estimates from docs/labor_reduction_map.md. Outputs a ranked
list of remaining stages with estimated minutes and the matching priority
tool.

Soft only: no invented content or media; no writes; no generation; no API.
Reduces sequential "how much work left / which stage costs the most"
decision labor across packets (compounding for every future packet).
Complements packet_priority_actions.py (actions) and highest_labor_stage.py
(global). Primary remaining gate remains OAuth secrets while STALL_OAUTH_IDLE.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Soft midpoints drawn from labor_reduction_map.md (do not invent new numbers).
STAGE_MINUTES = {
    "narration": 15.0,
    "script": 12.0,
    "assembly": 7.5,
    "research": 6.0,
    "post-publish": 5.5,
    "experiment": 5.0,
    "caption": 4.5,
    "qa": 3.5,
    "idea": 3.5,
    "cards": 2.5,
    "timeline": 2.0,
    "metadata": 2.0,
    "thumbnail": 2.0,
    "chapters": 2.5,
    "end-screen": 2.0,
}

STAGE_TOOLS = {
    "narration": "python3 tools/narration_priority_actions.py",
    "script": "python3 tools/script_priority_actions.py",
    "assembly": "python3 tools/assembly_priority_actions.py",
    "research": "python3 tools/research_priority_actions.py",
    "post-publish": "python3 tools/post_publish_priority_actions.py",
    "experiment": "python3 tools/experiment_priority_actions.py",
    "caption": "python3 tools/caption_priority_actions.py",
    "qa": "python3 tools/qa_priority_actions.py",
    "idea": "python3 tools/idea_priority_actions.py",
    "cards": "python3 tools/cards_priority_actions.py",
    "timeline": "python3 tools/timeline_priority_actions.py",
    "metadata": "python3 tools/metadata_priority_actions.py",
    "thumbnail": "python3 tools/thumbnail_priority_actions.py",
    "chapters": "python3 tools/chapters_priority_actions.py",
    "end-screen": "python3 tools/end_screen_priority_actions.py",
}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft remaining human-minutes estimate for a packet (no invent, no write)."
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

    incomplete: list[tuple[float, str, str]] = []

    if not has("idea.md"):
        incomplete.append((STAGE_MINUTES["idea"], "idea", "idea.md missing"))
    if not has("script.md") and not has("draft.md"):
        incomplete.append((STAGE_MINUTES["script"], "script", "script.md / draft.md missing"))
    if not has("claims.md") and not has("research.md"):
        incomplete.append((STAGE_MINUTES["research"], "research", "research/claims missing"))
    if not has_dir("vo"):
        incomplete.append((STAGE_MINUTES["narration"], "narration", "Selected VO directory empty or missing"))
    if not has_dir("cards"):
        incomplete.append((STAGE_MINUTES["cards"], "cards", "cards directory empty or missing"))
    if not has("timeline.md") and not has("assembly_plan.md"):
        incomplete.append((STAGE_MINUTES["timeline"], "timeline", "timeline / assembly plan missing"))
    if not has("captions.srt"):
        incomplete.append((STAGE_MINUTES["caption"], "caption", "captions.srt missing"))
    if not has("thumbnail.png") and not has("thumbnail_review.md"):
        incomplete.append((STAGE_MINUTES["thumbnail"], "thumbnail", "thumbnail missing"))
    if not has("chapters.md") and not has("chapters.txt"):
        incomplete.append((STAGE_MINUTES["chapters"], "chapters", "chapters missing"))
    if not has("end_screen.md") and not has("end_screen_prep.md"):
        incomplete.append((STAGE_MINUTES["end-screen"], "end-screen", "end-screen prep missing"))
    if not has("metadata.md") and not has("title.txt"):
        incomplete.append((STAGE_MINUTES["metadata"], "metadata", "metadata missing"))
    # QA is always soft-checkable
    incomplete.append((STAGE_MINUTES["qa"], "qa", "full QA / human sensory still recommended"))
    # Assembly and post-publish remain until real export / video id
    if not has("export/master.mp4") and not has("export/master.mp4".split("/")[-1]):
        incomplete.append((STAGE_MINUTES["assembly"], "assembly", "export/master not confirmed"))
    incomplete.append((STAGE_MINUTES["post-publish"], "post-publish", "requires real video id + window"))
    incomplete.append((STAGE_MINUTES["experiment"], "experiment", "requires collected metrics"))

    incomplete.sort(key=lambda x: -x[0])
    total = sum(m for m, _, _ in incomplete)

    print("PACKET LABOR ESTIMATE (soft midpoints; no invented content)")
    print(f"Packet: {packet}")
    print("Estimates remaining recurring human minutes from incomplete stage signals.")
    print("Numbers are soft midpoints from labor_reduction_map.md only.")
    print("=" * 76)
    print()
    print(f"Approximate remaining human minutes (sum of incomplete midpoints): ~{total:.1f}")
    print()
    print("## RANKED INCOMPLETE STAGES (highest minutes first)")
    for i, (mins, stage, reason) in enumerate(incomplete[:8], 1):
        tool = STAGE_TOOLS.get(stage, "python3 tools/packet_priority_actions.py")
        print(f"{i}. {stage} (~{mins:.1f} min) — {reason}")
        print(f"   next: {tool} {packet}")
    print()
    print("## NOTES")
    print("- Soft estimates only. Actual time varies; OAuth remains the sole publish gate.")
    print("- Use packet_priority_actions.py for ranked next-action commands.")
    print("- Primary remaining human gate: python3 tools/oauth_complete_guide.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
