#!/usr/bin/env python3
"""Prioritized cross-stage action list for a full packet.

Softly inspects presence of key artifacts across major stages (idea, script,
research, narration, cards, timeline/assembly, captions, metadata/thumbnail/
chapters/end-screen) and outputs a ranked list of the top 3–5 highest-leverage
next actions with the exact stage priority tool to run.

Soft only: no invented content, media, timings, or metadata; no writes; no API;
no secrets. Reduces sequential "which stage next?" decision labor across the
entire pre-upload path (compounding for every future packet).
Complements individual *_priority_actions.py tools and one-stop guides.
Primary remaining gate remains OAuth secrets while STALL_OAUTH_IDLE.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prioritized soft cross-stage action list for a packet (no invent, no write)."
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

    print("PACKET PRIORITY ACTIONS (soft ranked cross-stage list; no invented content)")
    print(f"Packet: {packet}")
    print("Aggregates presence signals across stages into top next actions.")
    print("Reduces sequential stage-selection decision labor on the full pre-upload path.")
    print("=" * 76)
    print()

    actions: list[tuple[int, str, str]] = []  # (priority, description, tool)

    if not has("idea.md"):
        actions.append((100, "idea.md missing — establish core idea before research or script", "python3 tools/idea_priority_actions.py"))
    if not has("script.md") and not has("draft.md"):
        actions.append((95, "script.md / draft.md missing — highest-labor text stage", "python3 tools/script_priority_actions.py"))
    if not has("claims.md") and not has("research.md"):
        actions.append((85, "claims or research grounding missing — claim scan / source table", "python3 tools/research_priority_actions.py"))
    if not has_dir("vo"):
        actions.append((90, "Selected VO not on disk — narration stage", "python3 tools/narration_priority_actions.py"))
    if not has_dir("cards"):
        actions.append((80, "Cards missing or incomplete — generate from assets.md", "python3 tools/cards_priority_actions.py"))
    if not has("timeline.md") and not has("assembly_plan.md"):
        actions.append((70, "timeline.md or assembly_plan.md missing — planning stage", "python3 tools/timeline_priority_actions.py"))
    if not has("captions.srt"):
        actions.append((60, "captions.srt missing — draft aligner then spot-check", "python3 tools/caption_priority_actions.py"))
    if not has("thumbnail.png") and not has("thumbnail_review.md"):
        actions.append((55, "thumbnail missing — thumbnail stage", "python3 tools/thumbnail_priority_actions.py"))
    if not has("chapters.md") and not has("chapters.txt"):
        actions.append((50, "chapters missing — navigation stage", "python3 tools/chapters_priority_actions.py"))
    if not has("end_screen.md") and not has("end_screen_prep.md"):
        actions.append((45, "end-screen prep missing — conversion stage", "python3 tools/end_screen_priority_actions.py"))
    if not has("metadata.md") and not has("title.txt"):
        actions.append((40, "metadata missing — title/desc/tags stage", "python3 tools/metadata_priority_actions.py"))

    if not actions:
        actions.append((30, "Text and media signals look present; run full QA then confirm human sensory review", "python3 tools/qa_priority_actions.py"))
        actions.append((20, "Packet looks ready for assembly verification", "python3 tools/assembly_priority_actions.py"))

    # Always surface the system gate
    actions.append((10, "System-level: OAuth secrets still the sole publish gate (do not poll)", "python3 tools/human_next_action.py"))

    actions.sort(key=lambda x: -x[0])
    top = actions[:5]

    print("## TOP PRIORITY ACTIONS (highest leverage first)")
    for i, (_, desc, tool) in enumerate(top, 1):
        print(f"{i}. {desc}")
        print(f"   next: {tool} {packet}")
    print()

    print("## RECOMMENDED FULL PATH")
    print(f"- status: python3 tools/status_report.py --packet {packet.relative_to(ROOT) if packet.is_relative_to(ROOT) else packet}")
    print(f"- stage summary: python3 tools/packet_stage_summary.py {packet}")
    print("- then follow the ranked stage priority tool above")
    print()
    print("Soft only. Do not invent content or media. Primary remaining human gate remains OAuth secrets while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
