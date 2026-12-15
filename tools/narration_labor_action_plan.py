#!/usr/bin/env python3
"""Print a prioritized action plan for the narration / Selected VO stage.

Checks script presence, spoken word readiness, selected take on disk (packet vo/),
and vo_session.md status. Produces prioritized soft flags + concrete actions +
recommended next commands. Reduces free-form VO readiness inspection.
Does not invent audio, write files, or call TTS. Soft only.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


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
        description="Prioritized soft action plan for narration / Selected VO stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("NARRATION LABOR ACTION PLAN (soft prioritized flags + actions; narration / Selected VO stage)")
    print(f"Packet: {packet}")
    print("Sources: script.md presence/words, vo/ selected take, vo_session.md status.")
    print("Soft only; no invent, no write, no TTS. Hard recording remains human or authorized fallback.")
    print("Do not invent a take or treat a report as proof of audio.")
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
    session = session_status(packet)

    print(f"Script present: {'yes' if has_script else 'NO'}")
    if has_script:
        print(f"Spoken words (approx): {spoken_words}")
    print(f"Selected take on disk: {'yes' if has_take else 'NO'}" + (f" ({take.name})" if has_take else ""))
    print(f"vo_session.md status: {session}")
    print()

    flags = []
    priority_items = []

    if not has_script:
        flags.append("missing_script")
        priority_items.append((4, "missing_script", "script.md missing"))
    elif spoken_words < 100:
        flags.append("low_spoken_words")
        priority_items.append((3, "low_spoken_words", f"Low spoken words ({spoken_words}); expand script first"))

    if not has_take:
        flags.append("selected_take_missing")
        priority_items.append((3, "selected_take_missing", "Selected take missing under packet vo/"))

    if session == "missing":
        flags.append("vo_session_missing")
        priority_items.append((2, "vo_session_missing", "vo_session.md missing"))
    elif session == "placeholder":
        flags.append("vo_session_placeholder")
        priority_items.append((2, "vo_session_placeholder", "vo_session.md still placeholder"))
    elif session == "ready-to-record" and not has_take:
        flags.append("ready_to_record")
        priority_items.append((2, "ready_to_record", "Session ready-to-record but take missing"))

    flag_str = ", ".join(flags) if flags else "none"
    print(f"Soft flags: {flag_str}")
    print()

    print("## PRIORITIZED ACTIONS (highest priority first; soft only)")
    if priority_items:
        priority_items.sort(key=lambda x: -x[0])
        for prio, kind, desc in priority_items[:6]:
            print(f"- {desc}")
            if kind == "missing_script":
                print("  Action: create or apply script.md (see tools/apply_script.py or script tools).")
            elif kind == "low_spoken_words":
                print("  Action: expand script to target bands before recording (see script_labor_action_plan.py).")
            elif kind == "selected_take_missing":
                print("  Action: record or generate authorized take to packet vo/NNN-slug-take-selected.wav (or .flac). Do not place at repo-root vo/.")
            elif kind in ("vo_session_missing", "vo_session_placeholder"):
                print("  Action: run tools/vo_session.py to generate reading card from WORDS.")
            elif kind == "ready_to_record":
                print("  Action: record the take to the named DROP path, then re-run vo_session.py --force.")
            else:
                print("  Action: review docs/narration.md and packet vo/ folder.")
    else:
        print("- No strong soft flags. Selected take present and session consistent. Focus on human confirmation of audio quality.")
    print()

    print("## RECOMMENDED NEXT (copy-paste ready)")
    p = str(packet)
    print(f"- generate session card: python3 tools/vo_session.py {p}")
    print(f"- force refresh session: python3 tools/vo_session.py {p} --force")
    print(f"- script expansion plan: python3 tools/script_labor_action_plan.py {p}")
    print()
    print("These targets reduce free-form narration / Selected VO inspection time. Prefer concrete actions.")
    print("Soft only; human still verifies. Do not invent audio. Prefer the human OAuth step for publish once local gates pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
