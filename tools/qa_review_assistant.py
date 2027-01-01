#!/usr/bin/env python3
"""Soft QA review assistant for focused human review on the QA stage.

Aggregates soft signals: media_qa.txt / qa_report.md presence and status (PASS/FAIL/unknown),
selected take presence/size/duration, card PNG count, export/master presence/size/ftyp.
Surfaces a prioritized list of review items so a human can focus the technical/sensory
spot-check instead of running multiple separate tools.

Soft only: no invented media or PASS results; no writes; no encode; no API.
Reduces sequential inspection + decision labor on QA review (compounding for every future packet).
Complements qa_one_stop_guide.py, qa_priority_actions.py, and media_qa.py.
"""

from __future__ import annotations

import argparse
import re
import sys
import wave
from pathlib import Path


def _extract_status(text: str) -> str:
    low = text.lower()
    if "gate: pass" in low or "overall: pass" in low or re.search(r"\bPASS\b", text):
        return "PASS"
    if "gate: fail" in low or "overall: fail" in low or re.search(r"\bFAIL\b", text):
        return "FAIL"
    return "unknown"


def find_selected_take(packet: Path) -> Path | None:
    vo_dir = packet / "vo"
    if not vo_dir.is_dir():
        return None
    for ext in (".wav", ".flac"):
        candidates = list(vo_dir.glob(f"*-take-selected{ext}"))
        if candidates:
            return candidates[0]
    return None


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


def count_card_pngs(packet: Path) -> int:
    count = 0
    for p in packet.rglob("*.png"):
        if "export" not in p.parts and "tmp" not in p.parts:
            count += 1
    return count


def export_ftyp_ok(path: Path) -> bool:
    try:
        data = path.read_bytes()[:12]
        return len(data) >= 8 and data[4:8] == b"ftyp"
    except OSError:
        return False


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft aggregated review signals for QA stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("QA REVIEW ASSISTANT (soft; focused review signals only)")
    print(f"Packet: {packet}")
    print("Aggregates QA artifact status, take presence, card count, export ftyp. No invented media.")
    print("=" * 76)
    print()

    qa_txt = packet / "media_qa.txt"
    qa_md = packet / "qa_report.md"
    has_qa = False
    qa_status = "missing"
    qa_source = "none"
    if qa_txt.is_file():
        has_qa = True
        qa_source = "media_qa.txt"
        text = qa_txt.read_text(encoding="utf-8", errors="replace")
        qa_status = _extract_status(text)
    elif qa_md.is_file():
        has_qa = True
        qa_source = "qa_report.md"
        text = qa_md.read_text(encoding="utf-8", errors="replace")
        qa_status = _extract_status(text)

    take = find_selected_take(packet)
    has_take = take is not None
    take_size = take.stat().st_size if has_take else 0
    take_dur = wav_duration_seconds(take) if take and take.suffix.lower() == ".wav" else None

    card_count = count_card_pngs(packet)

    export_path = packet / "export" / "master.mp4"
    has_export = export_path.is_file() and export_path.stat().st_size > 0
    export_size = export_path.stat().st_size if has_export else 0
    export_ok = has_export and export_ftyp_ok(export_path)

    print("## READINESS")
    print(f"- QA artifact: {'yes (' + qa_source + ')' if has_qa else 'NO'}")
    print(f"- QA status: {qa_status}")
    print(f"- Selected take: {'yes' if has_take else 'NO'}")
    if has_take:
        print(f"- Take size: {take_size} bytes")
        if take_dur is not None:
            print(f"- Take duration: {take_dur}s")
    print(f"- Card PNGs: {card_count}")
    print(f"- Export/master: {'yes' if has_export else 'NO'}")
    if has_export:
        print(f"- Export size: {export_size} bytes")
        print(f"- Export ftyp: {'yes' if export_ok else 'NO'}")
    print()

    print("## PRIORITIZED REVIEW")
    priorities = []
    if not has_qa:
        priorities.append("1. Generate or place media_qa.txt / qa_report.md (python3 tools/media_qa.py)")
    elif qa_status == "FAIL":
        priorities.append("2. QA status FAIL; review specific FAIL lines and fix assets (media_qa.py / qa_labor_action_plan.py)")
    elif qa_status == "unknown":
        priorities.append("3. QA artifact present but status unclear; re-run media_qa.py and capture output")
    if not has_take:
        priorities.append("4. No selected take under vo/; place authorized take then re-QA")
    elif take_size < 10000:
        priorities.append("5. Selected take unusually small; verify it is a real recording or generated take")
    if card_count == 0:
        priorities.append("6. No card PNGs found; generate or place 1920x1080 cards")
    elif card_count < 3:
        priorities.append(f"7. Only {card_count} card PNG(s); verify coverage against timeline")
    if not has_export:
        priorities.append("8. No export/master.mp4; complete assembly after VO + cards pass QA")
    elif not export_ok:
        priorities.append("9. Export present but missing ftyp; inspect or re-encode")
    if qa_status == "PASS" and has_take and card_count >= 3 and (not has_export or export_ok):
        priorities.append("10. Soft signals mostly clear. Human spot-check of VO levels, card visuals, and master if present")
    if not priorities:
        priorities.append("Basic soft signals clear. Focus human technical and sensory confirmation.")

    for p in priorities[:7]:
        print(f"- {p}")
    print()

    print("## NOTES")
    print("- Soft signals only. Human still owns hard-gate verification and sensory quality judgment.")
    print(f"- For one-stop checklist: python3 tools/qa_one_stop_guide.py {packet}")
    print(f"- For hard gate: python3 tools/media_qa.py {packet}")
    print("- Do not invent media or PASS results. Primary remaining human gate: python3 tools/oauth_complete_guide.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
