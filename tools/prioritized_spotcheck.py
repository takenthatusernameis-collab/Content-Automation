#!/usr/bin/env python3
"""Run only the highest-priority spot-check assistants for a packet.

Uses the same labor-map midpoint + file-presence estimates as review_dashboard.py
to identify stages with remaining minutes above a threshold, then runs only those
spotcheck assistants (via subprocess) and prints their reports plus a compact summary.

Does not invent content, rewrite files, or call YouTube. Hard gates remain elsewhere.
Reduces recurring review scan + invocation overhead by skipping clean/low-remaining stages.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"

# Same estimates as review_dashboard.py / human_review_priority.py (midpoints + presence bonuses)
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

def run_assistant(script: str, packet: Path) -> tuple[int, str]:
    cmd = [sys.executable, str(TOOLS / script), str(packet)]
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=60,
            cwd=str(ROOT),
        )
        output = result.stdout + (result.stderr or "")
        return result.returncode, output
    except Exception as e:
        return 1, f"Failed to run {script}: {e}\n"

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run only high-remaining-minutes spotchecks (prioritized; no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    parser.add_argument(
        "--threshold",
        type=float,
        default=0.5,
        help="Minimum remaining minutes to include a stage (default 0.5)",
    )
    parser.add_argument(
        "--max",
        type=int,
        default=5,
        help="Maximum number of stages to run (default 5)",
    )
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}")
        return 1

    print("PRIORITIZED SPOTCHECK (high-remaining stages only; no invent, no write)")
    print(f"Packet: {packet}")
    print(f"Threshold: >{args.threshold} min remaining; max {args.max} stages")
    print("Hard gates remain in individual scanners / apply_*.py. Soft flags only.")
    print("=" * 70)
    print()

    prioritized = estimate_remaining(packet)
    to_run = [(key, mins, label, tool) for key, mins, label, tool in prioritized if mins > args.threshold][: args.max]

    if not to_run:
        print("No stages above threshold. Packet looks low-remaining.")
        print("Run full suite if desired: python3 tools/spotcheck_suite.py", packet)
        return 0

    print(f"Running {len(to_run)} high-priority stage(s):")
    for key, mins, label, tool in to_run:
        print(f"  - {label} (~{mins:.1f} min) -> {tool}")
    print()

    for key, mins, label, tool in to_run:
        print(f"\n{'=' * 20} {label.upper()} (~{mins:.1f} min) {'=' * 20}\n")
        rc, output = run_assistant(tool, packet)
        print(output.rstrip())
        print()

    print("=" * 70)
    print("Prioritized run complete. Focus human time on any soft flags above.")
    print("Re-run after fixes, or use review_dashboard.py / full spotcheck_suite.py for the rest.")
    print("Once OAuth is set, remaining minutes drop further.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
