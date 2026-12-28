#!/usr/bin/env python3
"""Prioritized QA-stage action list that aggregates soft signals.

Checks presence of media_qa.txt or qa_report.md and extracts status,
selected VO under packet vo/, card PNG presence, and export/master.mp4
presence + basic ftyp sniff.
Outputs a ranked list of the top 3–5 highest-leverage next actions
with the exact tool command to run.

Soft only: no invented media or PASS results, no writes, no encode,
no API, no secrets.
Reduces decision labor on the QA stage (2–5 min) that feeds the
assembly and publish path by collapsing multiple sequential checks
into one prioritized package.
Complements qa_one_stop_guide.py and qa_labor_action_plan.py.
"""

from __future__ import annotations

import argparse
import re
import sys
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
        description="Prioritized soft action list for the QA stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    qa_txt = packet / "media_qa.txt"
    qa_md = packet / "qa_report.md"
    qa_status = "missing"
    if qa_txt.is_file():
        text = qa_txt.read_text(encoding="utf-8", errors="replace")
        qa_status = _extract_status(text)
    elif qa_md.is_file():
        text = qa_md.read_text(encoding="utf-8", errors="replace")
        qa_status = _extract_status(text)

    take = find_selected_take(packet)
    has_take = take is not None
    card_count = count_card_pngs(packet)
    export_path = packet / "export" / "master.mp4"
    has_export = export_path.is_file() and export_path.stat().st_size > 0
    export_ok = has_export and export_ftyp_ok(export_path)

    print("QA PRIORITY ACTIONS (soft ranked list; no invented media or PASS)")
    print(f"Packet: {packet}")
    print("Aggregates QA artifact status, selected-take presence, card PNG count, and export ftyp.")
    print("Reduces sequential check + decision labor on the QA stage that feeds assembly and publish.")
    print("=" * 76)
    print()

    actions: list[tuple[int, str, str]] = []  # (priority, description, tool)

    if qa_status == "missing":
        actions.append((100, "No media_qa.txt or qa_report.md — run media QA to capture hard gate status", "python3 tools/media_qa.py"))
    elif qa_status == "FAIL":
        actions.append((95, "QA gate FAIL — review specific FAIL lines and fix underlying assets", "python3 tools/qa_labor_action_plan.py"))
    elif qa_status == "unknown":
        actions.append((85, "QA artifact present but status unclear — re-run media_qa.py and capture output", "python3 tools/media_qa.py"))

    if not has_take:
        actions.append((90, "No selected take under packet vo/ — place authorized take then re-run QA", "python3 tools/narration_priority_actions.py"))
    if card_count == 0:
        actions.append((80, "No card PNGs found — generate or place 1920x1080 cards per assets.md", "python3 tools/cards_one_stop_guide.py"))
    elif card_count < 3:
        actions.append((60, f"Only {card_count} card PNG(s) — verify coverage against timeline beats", "python3 tools/cards_one_stop_guide.py"))

    if not has_export:
        actions.append((50, "No export/master.mp4 — complete assembly after VO + cards pass QA", "python3 tools/assembly_priority_actions.py"))
    elif not export_ok:
        actions.append((70, "export/master.mp4 present but missing ftyp box — re-encode or inspect", "python3 tools/media_qa.py"))

    if qa_status == "PASS" and has_take and card_count >= 3 and (not has_export or export_ok):
        actions.append((10, "Soft flags clear; confirm human spot-check of VO/cards then proceed to assembly or publish prep", "python3 tools/qa_one_stop_guide.py"))

    # Sort by priority descending, take top 5
    actions.sort(key=lambda x: -x[0])
    top = actions[:5]

    print("## TOP PRIORITY ACTIONS (highest leverage first)")
    if not top:
        print("- No major soft flags. Focus on human confirmation of technical and sensory quality.")
        print(f"  next: python3 tools/qa_labor_action_plan.py {packet}")
    else:
        for i, (_, desc, tool) in enumerate(top, 1):
            print(f"{i}. {desc}")
            print(f"   next: {tool} {packet}")
    print()

    print("## RECOMMENDED FULL PATH")
    print(f"- one-stop starter: python3 tools/qa_one_stop_guide.py {packet}")
    print(f"- labor plan: python3 tools/qa_labor_action_plan.py {packet}")
    print(f"- hard gate: python3 tools/media_qa.py {packet}")
    print()
    print("Soft only. Do not invent media or PASS results. Primary remaining human gate remains OAuth secrets while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
