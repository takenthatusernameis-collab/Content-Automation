#!/usr/bin/env python3
"""One-stop soft guide for narration / Selected VO readiness and spot-check.

Extracts existing script presence/words, selected-take presence/size, and
vo_session.md status. Prints a copy-paste recording/spot-check checklist
with guiding questions for script readiness, session card, recording quality
(clarity, pace, delivery), correct placement, and human verification.
Soft only; no invented audio, no writes, no TTS, no API, no secrets.

Reduces sequential tool runs and decision labor on the narration / Selected VO
stage (0–30 min) that feeds the assembly path by delivering a complete starting
package. Complements narration_full_check.py and narration_labor_action_plan.py.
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
        description="One-stop soft guide for narration / Selected VO (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("NARRATION ONE-STOP GUIDE (soft; copy-paste ready; no invented audio)")
    print(f"Packet: {packet}")
    print("Combines existing state + recording/spot-check checklist + guiding questions + next commands.")
    print("Reduces sequential runs on the narration / Selected VO stage that feeds assembly.")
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

    print("## EXTRACTED STATE")
    print(f"- Script present: {'yes' if has_script else 'NO'}")
    if has_script:
        print(f"- Approximate spoken words: {spoken_words}")
    if take:
        size = take.stat().st_size
        print(f"- Selected take: {take.name} ({size} bytes)")
        if size < MIN_TAKE_BYTES:
            print(f"  (tiny: under {MIN_TAKE_BYTES} bytes)")
    else:
        print("- Selected take: missing (expected under vo/*-take-selected.wav or .flac)")
    print(f"- vo_session.md status: {session}")
    print()

    print("## NARRATION / SELECTED VO CHECKLIST (paste into notes; fill only with real observations)")
    print()
    print("# Narration readiness and spot-check notes")
    print()
    print("## 1. Script readiness")
    print("- Script present and spoken words sufficient: [yes/no]")
    print("  Guiding questions:")
    print("  - Does script.md contain clear WORDS blocks covering the full structure?")
    print("  - Are spoken words above the low threshold (~100) so recording is worthwhile?")
    if has_script and spoken_words < LOW_WORDS_THRESHOLD:
        print(f"  - Current estimate: {spoken_words} words (flagged low).")
    print()
    print("## 2. Session card and preparation")
    print("- vo_session.md ready: [yes after vo_session.py]")
    print("  Guiding questions:")
    print("  - Has the reading card been generated from current WORDS?")
    print("  - Is status ready-to-record (or recorded) rather than placeholder/missing?")
    print()
    print("## 3. Recording quality and delivery")
    print("- Clarity, pace, and delivery confirmed: [yes after human listen]")
    print("  Guiding questions:")
    print("  - Is the take clear, without excessive noise or clipping?")
    print("  - Does pacing match the calm operational voice (no rushing or dragging)?")
    print("  - Are mechanism terms and numbers delivered exactly as written?")
    print()
    print("## 4. Correct placement")
    print("- Take is under packet vo/ with correct name: [yes]")
    print("  Guiding questions:")
    print("  - Is the file at videos/NNN-slug/vo/NNN-slug-take-selected.wav (or .flac), not repo-root vo/?")
    print("  - Size is reasonable (not tiny or truncated)?")
    print()
    print("## 5. Human verification")
    print("- Audio quality approved for assembly: [yes]")
    print("- Ready to advance: [only after human confirmation]")
    print()

    print("## SOFT READINESS HINTS")
    print("- Do not invent a take or treat a report as proof of audio.")
    print("- Hard recording remains human (or authorized fallback after deadline).")
    print("- Primary remaining step is still the human OAuth while STALL_OAUTH_IDLE.")
    print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- full check: python3 tools/narration_full_check.py {p}")
    print(f"- labor plan: python3 tools/narration_labor_action_plan.py {p}")
    print(f"- generate/refresh session: python3 tools/vo_session.py {p}")
    if session in ("placeholder", "missing") or not has_script:
        print(f"- force refresh: python3 tools/vo_session.py {p} --force")
    print(f"- recording checklist (local write): python3 tools/recording_session_checklist.py {p}")
    print(f"- or single next: python3 tools/next_best_action.py {p}")
    print()
    print("Fill the checklist only with real observations after a take exists or before recording.")
    print("Do not invent audio. Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
