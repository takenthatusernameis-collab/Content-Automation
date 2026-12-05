#!/usr/bin/env python3
"""Run all structured spot-check assistants for a packet and summarize soft flags.

Invokes the existing individual assistants (idea, research, script, quality, metadata, caption, thumbnail,
studio pin/end-screen, experiment, completeness, assets, vo, assembly, media_qa, timeline, script_expand,
format_structure, script_focus) via subprocess. Prints each full report separated by banners,
then a compact summary of which stages raised soft flags.
Does not invent content, rewrite files, or call YouTube. Hard gates remain elsewhere.
Reduces recurring review minutes by replacing eighteen separate invocations with one command.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"

ASSISTANTS = [
    ("idea", "idea_spotcheck_assistant.py"),
    ("research", "research_spotcheck_assistant.py"),
    ("script", "script_spotcheck_assistant.py"),
    ("quality", "quality_spotcheck_assistant.py"),
    ("metadata", "metadata_spotcheck_assistant.py"),
    ("caption", "caption_spotcheck_assistant.py"),
    ("thumbnail", "thumbnail_spotcheck_assistant.py"),
    ("studio_pin_end_screen", "studio_pin_end_screen_spotcheck_assistant.py"),
    ("experiment", "experiment_spotcheck_assistant.py"),
    ("completeness", "packet_completeness_assistant.py"),
    ("assets", "assets_spotcheck_assistant.py"),
    ("vo", "vo_spotcheck_assistant.py"),
    ("assembly", "assembly_spotcheck_assistant.py"),
    ("media_qa", "media_qa_spotcheck_assistant.py"),
    ("timeline", "timeline_spotcheck_assistant.py"),
    ("script_expand", "script_expand_spotcheck_assistant.py"),
    ("format_structure", "format_structure_spotcheck.py"),
    ("script_focus", "script_focus_spotcheck.py"),
]


def run_assistant(name: str, script: str, packet: Path) -> tuple[int, str]:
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


def raised_flags(output: str) -> bool:
    """True if the assistant printed soft flags (not the clean 'No soft flags' case)."""
    lines = output.lower().splitlines()
    for line in lines:
        if "soft flags" in line and "no soft flags" not in line and "soft flag summary" not in line:
            return True
        if line.strip().startswith("- ") and any(
            kw in line for kw in ("missing", "short", "long", "too_", "few_", "many_", "weak", "placeholder", "near_max", "gap", "not_allowed", "non_numeric", "still_template", "no_real", "stub", "anti_slop", "out_of_band", "mechanism_not", "concrete", "missing_", "no_planned", "status_not", "status_placeholder", "status_ready", "tiny_", "missing_selected", "gate_hold", "media_qa_", "not_ready", "ffmpeg_missing", "export_not", "not_ok", "gate_fail", "export_not_decodable", "vo_missing", "cards_incomplete", "sections_out", "missing_spoken", "comment_word", "hook_out", "payoff_out", "cta_out", "body_out", "total_out", "missing_hook", "missing_payoff", "missing_cta", "beats_out", "section_band", "cadence_or", "spoken_words_comment")
        ):
            return True
    return False


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run all spot-check assistants and summarize soft flags (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}")
        return 1

    print("SPOTCHECK SUITE (aggregates structured review lists; no invent, no write)")
    print(f"Packet: {packet}")
    print("Hard gates remain in individual scanners / apply_*.py / set_status / youtube_upload dry-run / experiment_loop.py / assemble.py / media_qa.py / timeline.py / expand_prompt.py.")
    print("=" * 70)
    print()

    summary = []
    for name, script in ASSISTANTS:
        print(f"\n{'=' * 20} {name.upper()} {'=' * 20}\n")
        rc, output = run_assistant(name, script, packet)
        print(output.rstrip())
        flags = raised_flags(output)
        status = "FLAGS" if flags else "clean"
        if rc != 0 and not flags:
            status = "missing/error"
        summary.append((name, status, rc))

    print("\n" + "=" * 70)
    print("SUITE SUMMARY (soft flags only; human still verifies)")
    for name, status, rc in summary:
        mark = "!" if status == "FLAGS" else " "
        print(f"  {mark} {name:25s} {status}")
    print()
    print("One-command review replaces separate invocations of each assistant.")
    print("Spot-check time is reduced by scanning this consolidated output.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
