#!/usr/bin/env python3
"""Print a portfolio-level soft summary of remaining human labor across packet directories.

Scans videos/ (excluding _template) for packet folders, runs a lightweight presence/flag
check inspired by the stage labor plans (no full subprocess calls for speed), and aggregates
estimated remaining minutes + top soft flags per packet. Soft only; no invent, no write,
no secrets, no dispatch.
Reduces future sequential inspection labor once multiple packets exist by surfacing which
packets have the largest remaining effort first.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VIDEOS = ROOT / "videos"

# Midpoint estimates from docs/labor_reduction_map.md (soft prioritization only)
STAGE_MINUTES = {
    "script": 9.0,
    "research": 6.0,
    "post_publish": 5.5,
    "caption": 4.5,
    "experiment": 5.0,
    "idea": 3.5,
    "qa": 3.5,
    "thumbnail": 2.0,
    "metadata": 2.0,
    "timeline": 2.0,
    "cards": 2.5,
    "narration": 15.0,
    "assembly": 7.5,
}


def _is_packet(path: Path) -> bool:
    if not path.is_dir() or path.name.startswith(".") or path.name == "_template":
        return False
    # Lightweight: has any of the core text files that define a packet
    return any((path / name).is_file() for name in ("idea.md", "script.md", "assets.md", "status.md"))


def _soft_flags_for_packet(packet: Path) -> list[str]:
    flags = []
    if not (packet / "idea.md").is_file():
        flags.append("missing_idea.md")
    if not (packet / "script.md").is_file():
        flags.append("missing_script.md")
    if not (packet / "research.md").is_file() and not (packet / "sources.md").is_file():
        flags.append("missing_research")
    # Soft presence only; detailed plans remain available
    if not (packet / "vo").is_dir() and not any(packet.glob("vo/*selected*")):
        flags.append("no_selected_vo_dir")
    if not (packet / "cards").is_dir():
        flags.append("no_cards_dir")
    if not (packet / "export" / "master.mp4").is_file():
        flags.append("no_export_master")
    # Additional lightweight text/media presence for better estimates
    if not (packet / "publish.md").is_file():
        flags.append("missing_publish.md")
    if not (packet / "captions.srt").is_file() and not (packet / "captions.md").is_file():
        flags.append("missing_captions")
    if not (packet / "thumbnail.png").is_file() and not (packet / "thumbnail.md").is_file():
        flags.append("missing_thumbnail")
    if not (packet / "vo_session.md").is_file():
        flags.append("missing_vo_session")
    if not (packet / "experiment_baseline.json").is_file() and not (packet / "experiment_notes.md").is_file():
        flags.append("missing_experiment_prep")
    return flags


def _estimated_minutes(flags: list[str]) -> float:
    # Rough mapping of common flags to stages (soft)
    minutes = 0.0
    if any("idea" in f for f in flags):
        minutes += STAGE_MINUTES["idea"]
    if any("script" in f for f in flags):
        minutes += STAGE_MINUTES["script"]
    if any("research" in f for f in flags):
        minutes += STAGE_MINUTES["research"]
    if any("vo" in f or "narration" in f for f in flags):
        minutes += STAGE_MINUTES["narration"]
    if any("cards" in f for f in flags):
        minutes += STAGE_MINUTES["cards"]
    if any("export" in f or "assembly" in f for f in flags):
        minutes += STAGE_MINUTES["assembly"]
    if any("qa" in f for f in flags):
        minutes += STAGE_MINUTES["qa"]
    if any("caption" in f for f in flags):
        minutes += STAGE_MINUTES["caption"]
    if any("thumbnail" in f for f in flags):
        minutes += STAGE_MINUTES["thumbnail"]
    if any("publish" in f or "metadata" in f for f in flags):
        minutes += STAGE_MINUTES["metadata"]
    if any("experiment" in f for f in flags):
        minutes += STAGE_MINUTES["experiment"]
    # Always include a small baseline if any flags
    if flags and minutes == 0:
        minutes = 2.0
    return minutes


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Portfolio soft labor summary across packets (no invent, no write)."
    )
    parser.add_argument("--videos", type=Path, default=VIDEOS, help="videos/ directory")
    args = parser.parse_args()
    videos = args.videos.resolve()
    if not videos.is_dir():
        print(f"Not a directory: {videos}", file=sys.stderr)
        return 1

    print("PORTFOLIO LABOR SUMMARY (soft aggregated remaining effort across packets)")
    print(f"Videos dir: {videos}")
    print("Soft only; no invent, no write, no secrets, no dispatch. Hard gates remain elsewhere.")
    print("Lightweight presence checks only; use unified_labor_action_plan.py for detailed per-packet plans.")
    print("=" * 76)
    print()

    packets = sorted(p for p in videos.iterdir() if _is_packet(p))
    if not packets:
        print("- No packet directories found (excluding _template).")
        print("## RECOMMENDED NEXT")
        print("- Scaffold with tools/next_topic.py / new_packet.py if authorized, or inspect videos/.")
        return 0

    summaries = []
    for packet in packets:
        flags = _soft_flags_for_packet(packet)
        mins = _estimated_minutes(flags)
        summaries.append((packet.name, flags, mins))

    # Sort by estimated minutes descending
    summaries.sort(key=lambda x: -x[2])

    print("## PACKETS (highest estimated remaining minutes first)")
    total_mins = 0.0
    for name, flags, mins in summaries:
        flag_str = ", ".join(flags) if flags else "none (lightweight)"
        print(f"- {name} (~{mins:.1f} min): {flag_str}")
        total_mins += mins

    print()
    print("## ESTIMATED TOTAL REMAINING MINUTES (soft; lightweight flags only)")
    print(f"- Approximate portfolio total: ~{total_mins:.1f} min")
    print("- Rough planning number only. Actual time varies. Does not invent readiness.")
    print("- Detailed stage plans: python3 tools/unified_labor_action_plan.py PACKET")

    print()
    print("## RECOMMENDED NEXT")
    if summaries and summaries[0][1]:
        top = summaries[0][0]
        print(f"- Start with highest-effort packet: python3 tools/unified_labor_action_plan.py videos/{top}")
        print("- Or address specific stages with the matching *_labor_action_plan.py")
    else:
        print("- Lightweight flags clear. Prefer the human OAuth step for publish.")
        print("  python3 tools/oauth_complete_guide.py")
    print()
    print("This summary reduces sequential free-form inspection across multiple future packets.")
    print("Soft only. Do not invent media. Primary remaining step remains human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
