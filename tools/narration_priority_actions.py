#!/usr/bin/env python3
"""Prioritized narration-stage action list that aggregates soft signals.

Reads script.md presence/spoken words, selected take under packet vo/,
and vo_session.md status. Outputs a ranked list of the top 3–5 highest-leverage
next actions with the exact tool command to run.

Soft only: no invented audio, no writes, no TTS, no API, no secrets.
Reduces decision labor on the highest-variance narration / Selected VO stage (0–30 min)
by collapsing multiple sequential checks into one prioritized package.
Complements narration_one_stop_guide.py and narration_labor_action_plan.py.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

MIN_TAKE_BYTES = 1000
LOW_WORDS_THRESHOLD = 100


def count_spoken_words(text: str) -> int:
    cleaned = re.sub(r"[^\w\s'-]", " ", text or "")
    return len([w for w in cleaned.split() if w.strip()])


def find_selected_take(packet: Path) -> Path | None:
    vo_dir = packet / "vo"
    if not vo_dir.is_dir():
        return None
    for ext in (".wav", ".flac"):
        candidates = list(vo_dir.glob(f"*-take-selected{ext}"))
        if candidates:
            return candidates[0]
    return None


def session_status(packet: Path) -> str:
    path = packet / "vo_session.md"
    if not path.is_file():
        return "missing"
    text = path.read_text(encoding="utf-8", errors="replace").lower()
    if "status: recorded" in text:
        return "recorded"
    if "status: ready-to-record" in text:
        return "ready-to-record"
    if "status: placeholder" in text:
        return "placeholder"
    return "unknown"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prioritized soft action list for the narration / Selected VO stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    script_path = packet / "script.md"
    has_script = script_path.is_file()
    spoken_words = 0
    if has_script:
        text = script_path.read_text(encoding="utf-8", errors="replace")
        spoken_words = count_spoken_words(text)

    take = find_selected_take(packet)
    has_take = take is not None
    take_size = take.stat().st_size if has_take else 0
    session = session_status(packet)

    print("NARRATION PRIORITY ACTIONS (soft ranked list; no invented audio)")
    print(f"Packet: {packet}")
    print("Aggregates script readiness, selected-take presence/size, and vo_session status.")
    print("Reduces sequential check + decision labor on the narration stage.")
    print("=" * 76)
    print()

    actions: list[tuple[int, str, str]] = []  # (priority, description, tool)

    if not has_script:
        actions.append((100, "Create or apply script.md (WORDS blocks required before recording)", "python3 tools/apply_script.py"))
    elif spoken_words < LOW_WORDS_THRESHOLD:
        actions.append((90, f"Expand script (currently ~{spoken_words} spoken words; below useful threshold)", "python3 tools/script_priority_actions.py"))

    if not has_take:
        actions.append((85, "Record or materialize selected take to packet vo/*-take-selected.wav (or .flac)", "python3 tools/vo_session.py"))
    elif take_size < MIN_TAKE_BYTES:
        actions.append((75, f"Selected take is tiny ({take_size} bytes); verify or replace with a real take", "python3 tools/media_qa.py"))

    if session in ("missing", "placeholder"):
        actions.append((60, "Generate or refresh vo_session.md reading card from current WORDS", "python3 tools/vo_session.py"))
    elif session == "ready-to-record" and not has_take:
        actions.append((55, "Session is ready-to-record; record the named take then refresh session", "python3 tools/vo_session.py"))

    if has_take and has_script and session == "recorded":
        actions.append((30, "Human spot-check of take clarity, pace, and exact delivery of mechanism terms", "python3 tools/narration_one_stop_guide.py"))

    # Sort by priority descending, take top 5
    actions.sort(key=lambda x: -x[0])
    top = actions[:5]

    print("## TOP PRIORITY ACTIONS (highest leverage first)")
    if not top:
        print("- No major soft flags. Focus on human confirmation of audio quality and correct packet-relative placement.")
        print(f"  next: python3 tools/narration_labor_action_plan.py {packet}")
    else:
        for i, (_, desc, tool) in enumerate(top, 1):
            print(f"{i}. {desc}")
            print(f"   next: {tool} {packet}")
    print()

    print("## RECOMMENDED FULL PATH")
    print(f"- one-stop starter: python3 tools/narration_one_stop_guide.py {packet}")
    print(f"- labor plan: python3 tools/narration_labor_action_plan.py {packet}")
    print(f"- session card: python3 tools/vo_session.py {packet}")
    print()
    print("Soft only. Do not invent audio. Primary remaining human gate remains OAuth secrets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
