#!/usr/bin/env python3
"""Soft narration review assistant for focused human listen/spot-check on the high-labor narration stage.

Aggregates soft signals: script readiness/word count, selected take presence/size/duration (WAV),
vo_session status, and basic listen-point suggestions (start/middle/end, silence/pace hints).
Surfaces a prioritized list of review items so a human can focus the ear check instead of
running multiple separate tools.

Soft only: no invented audio or media; no writes; no generation; no API; no ffmpeg.
Reduces sequential inspection + decision labor on narration spot-check (compounding for
every future packet). Complements narration_full_check.py, media_qa.py, and vo_session.py.
"""

from __future__ import annotations

import argparse
import re
import sys
import wave
from pathlib import Path

MIN_TAKE_BYTES = 1000
LOW_WORDS_THRESHOLD = 100
TARGET_WPM = 150  # soft estimate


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


def wav_duration_seconds(path: Path) -> float | None:
    try:
        with wave.open(str(path), "rb") as wf:
            frames = wf.getnframes()
            rate = wf.getframerate()
            if rate > 0 and frames > 0:
                return round(frames / float(rate), 1)
    except Exception:
        pass
    return None


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft aggregated review signals for narration spot-check (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("NARRATION REVIEW ASSISTANT (soft; focused listen/spot-check signals only)")
    print(f"Packet: {packet}")
    print("Aggregates readiness, take presence/duration, session status, listen points. No invented audio.")
    print("=" * 76)
    print()

    script_path = packet / "script.md"
    has_script = script_path.is_file()
    spoken_words = 0
    if has_script:
        text = script_path.read_text(encoding="utf-8", errors="replace")
        spoken_words = count_spoken_words(text)

    take = find_selected_take(packet)
    has_take = take is not None
    take_size = take.stat().st_size if has_take else 0
    duration = wav_duration_seconds(take) if has_take and take.suffix.lower() == ".wav" else None
    session = session_status(packet)

    print("## READINESS")
    print(f"- Script present: {'yes' if has_script else 'NO'}")
    if has_script:
        print(f"- Spoken words: {spoken_words} (low threshold {LOW_WORDS_THRESHOLD})")
        if spoken_words > 0:
            est_min = round(spoken_words / TARGET_WPM, 1)
            print(f"- Soft duration estimate from words: ~{est_min} min")
    print(f"- Selected take: {'yes' if has_take else 'missing'} ({take_size} bytes)")
    if duration is not None:
        print(f"- WAV duration: {duration}s")
    print(f"- vo_session status: {session}")
    print()

    print("## LISTEN POINTS (human ear)")
    if has_take and duration and duration > 10:
        print(f"- Start (0-15s): clarity, hook delivery, no excessive noise/clip")
        mid = round(duration / 2, 0)
        print(f"- Middle (~{int(mid)}s): pace, energy consistency, mechanism terms")
        print(f"- End (last 15s): trailing silence, clean close")
        if duration > 180:
            print("- Long take: sample 2-3 additional mid points for drift")
    elif has_take:
        print("- Short or non-WAV take: full listen for clarity and exact wording")
    else:
        print("- No take yet: generate session card then record")
    print()

    # Prioritized review
    print("## PRIORITIZED REVIEW")
    priorities = []
    if not has_script:
        priorities.append("1. Ensure script.md with WORDS exists before any recording")
    elif spoken_words < LOW_WORDS_THRESHOLD:
        priorities.append(f"2. Expand script (only {spoken_words} words; not worth full recording yet)")
    if not has_take:
        priorities.append("3. Materialize or record selected take to packet vo/*-take-selected.wav")
    elif take_size < MIN_TAKE_BYTES:
        priorities.append(f"4. Take is tiny ({take_size} bytes); verify it is a real recording")
    if session in ("missing", "placeholder"):
        priorities.append("5. Refresh vo_session.md from current WORDS")
    if has_take and session != "recorded":
        priorities.append("6. Session status does not match take presence; refresh after confirmation")
    if has_take and duration and spoken_words > 0:
        expected = spoken_words / TARGET_WPM * 60
        if abs(duration - expected) > expected * 0.4:
            priorities.append("7. Duration differs substantially from word estimate; check pace or completeness")
    if has_take:
        priorities.append("8. Human listen for clarity, pace, exact delivery of key terms (media_qa.py for levels)")
    if not priorities:
        priorities.append("Basic soft signals clear. Focus human spot-check of audio quality.")

    for p in priorities[:6]:  # top few
        print(f"- {p}")
    print()

    print("## NOTES")
    print("- Soft signals only. Human still owns the final ear judgment and any trim/gain.")
    print(f"- For detailed levels (peak/RMS/silence/clip): python3 tools/media_qa.py {packet}")
    print("- Primary remaining human gate: python3 tools/oauth_complete_guide.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
