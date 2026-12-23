#!/usr/bin/env python3
"""Soft combined narration check: extraction, presence/size/status flags, next actions.

Extracts script presence and approximate spoken word count, finds selected take under
packet vo/, reports size, and reads vo_session.md status.
Flags missing_script/low_spoken_words/selected_take_missing/vo_session_missing/placeholder/tiny;
summarizes, and prints recommended next tools.
Soft only; no invented content, no writes, no TTS, no generation.
Reduces narration / Selected VO inspection labor (0–30 min) that feeds the assembly path.
Complements narration_labor_action_plan.py and vo_session.py.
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
        description="Soft combined narration check: extraction, presence/size/status flags, next actions (no invent)"
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("NARRATION FULL CHECK (soft; extraction + presence/size/status flags + next actions)")
    print(f"Packet: {packet}")
    print("Combines script word count, selected-take presence/size, vo_session status, summary, and next-tool recommendations.")
    print("Complements narration_labor_action_plan.py and vo_session.py. Use before recording or assembly.")
    print("=" * 76)
    print()

    script_path = packet / "script.md"
    has_script = script_path.is_file()
    spoken_words = 0
    if has_script:
        text = script_path.read_text(encoding="utf-8", errors="replace")
        spoken_words = count_spoken_words(text)

    take = find_selected_take(packet)
    session = session_status(packet)

    print("## EXTRACTED SUMMARY")
    print(f"- Script present: {'yes' if has_script else 'NO'}")
    if has_script:
        print(f"- Approximate spoken words: {spoken_words}")
    if take:
        size = take.stat().st_size
        print(f"- Selected take: {take.name} ({size} bytes)")
    else:
        print("- Selected take: missing (expected under vo/*-take-selected.wav or .flac)")
    print(f"- vo_session.md status: {session}")
    print()

    flags = []
    if not has_script:
        flags.append("missing_script")
    elif spoken_words < LOW_WORDS_THRESHOLD:
        flags.append(f"low_spoken_words ({spoken_words})")
    if take is None:
        flags.append("selected_take_missing")
    elif take.stat().st_size < MIN_TAKE_BYTES:
        flags.append(f"tiny_take ({take.stat().st_size} bytes)")
    if session == "missing":
        flags.append("vo_session_missing")
    elif session == "placeholder":
        flags.append("vo_session_placeholder")
    elif session == "ready-to-record" and take is None:
        flags.append("ready_to_record_but_missing_take")

    print("## FLAGS")
    if flags:
        for f in flags:
            print(f"- {f}")
    else:
        print("- No strong presence/size/status flags")
    print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- labor plan: python3 tools/narration_labor_action_plan.py {p}")
    print(f"- generate session card: python3 tools/vo_session.py {p}")
    if session in ("placeholder", "missing") or not has_script:
        print(f"- force refresh session: python3 tools/vo_session.py {p} --force")
    if not has_script or (has_script and spoken_words < LOW_WORDS_THRESHOLD):
        print(f"- script expansion: python3 tools/script_labor_action_plan.py {p}")
    print("- re-run this after changes")
    print()
    print("Human verifies final audio quality (clarity, pace, delivery). Do not invent a take or treat a report as proof of readiness.")
    print("Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
