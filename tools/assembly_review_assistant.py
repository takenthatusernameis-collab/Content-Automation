#!/usr/bin/env python3
"""Soft assembly review assistant for focused human review on the high-labor assembly stage.

Aggregates soft signals: selected take presence/size, cards planned vs present,
timeline/plan presence, export/master presence/size/ftyp header, and basic
consistency notes.
Surfaces a prioritized list of review items so a human can focus the master
spot-check instead of running multiple separate tools.

Soft only: no invented media; no writes; no ffmpeg execute; no API.
Reduces sequential inspection + decision labor on assembly review (compounding
for every future packet). Complements assembly_full_check.py,
assembly_priority_actions.py, and assembly_spotcheck_assistant.py.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

MIN_TAKE_BYTES = 1000
MIN_EXPORT_BYTES = 1000


def find_selected_take(packet: Path) -> Path | None:
    vo_dir = packet / "vo"
    if not vo_dir.is_dir():
        return None
    for ext in (".wav", ".flac"):
        candidates = list(vo_dir.glob(f"*-take-selected{ext}"))
        if candidates:
            return candidates[0]
    return None


def cards_status(packet: Path) -> tuple[int, int]:
    assets = packet / "assets.md"
    planned = 0
    if assets.is_file():
        text = assets.read_text(encoding="utf-8", errors="replace").lower()
        planned = text.count(".png") or text.count("card")
    present = len(list(packet.glob("*.png")))
    cards_dir = packet / "cards"
    if cards_dir.is_dir():
        present += len(list(cards_dir.glob("*.png")))
    return planned, present


def inspect_export(path: Path) -> dict:
    if not path.is_file():
        return {"ok": False, "error": "missing"}
    size = path.stat().st_size
    result = {"ok": True, "size": size}
    if size < MIN_EXPORT_BYTES:
        result["too_small"] = True
    try:
        with path.open("rb") as f:
            head = f.read(32)
            result["has_ftyp"] = b"ftyp" in head
    except Exception as e:
        result["ok"] = False
        result["error"] = str(e)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft aggregated review signals for assembly stage (no invent, no write, no execute)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("ASSEMBLY REVIEW ASSISTANT (soft; focused review signals only)")
    print(f"Packet: {packet}")
    print("Aggregates take, cards, plan, export presence/size/header. No invented media.")
    print("=" * 76)
    print()

    take = find_selected_take(packet)
    has_take = take is not None
    take_size = take.stat().st_size if has_take else 0
    planned, present = cards_status(packet)
    has_plan = (packet / "timeline.md").is_file() or (packet / "assembly_plan.md").is_file()
    export_path = packet / "export" / "master.mp4"
    exp = inspect_export(export_path)

    print("## READINESS")
    if has_take:
        print(f"- Selected take: {take.name} ({take_size} bytes)")
    else:
        print("- Selected take: missing (expected under vo/*-take-selected.wav or .flac)")
    print(f"- Cards: planned~{planned} present~{present}")
    print(f"- Timeline/plan: {'yes' if has_plan else 'NO'}")
    if exp.get("ok"):
        ftyp = "yes" if exp.get("has_ftyp") else "NO"
        print(f"- export/master.mp4: present ({exp['size']} bytes), ftyp={ftyp}")
    else:
        print(f"- export/master.mp4: {exp.get('error', 'missing or unreadable')}")
    print()

    print("## PRIORITIZED REVIEW")
    priorities = []
    if not has_take:
        priorities.append("1. Ensure authorized selected take exists in packet vo/*-take-selected.* (narration_priority_actions.py)")
    elif take_size < MIN_TAKE_BYTES:
        priorities.append(f"2. Selected take is tiny ({take_size} bytes); verify or replace with a real take (media_qa.py)")
    if present == 0 and planned > 0:
        priorities.append(f"3. Cards missing on disk (planned ~{planned}); generate or place per assets.md (cards_one_stop_guide.py)")
    elif present < planned and planned > 0:
        priorities.append(f"4. Cards incomplete (present ~{present} / planned ~{planned})")
    if not has_plan:
        priorities.append("5. Generate or review timeline / assembly plan (timeline_one_stop_guide.py)")
    if not exp.get("ok"):
        priorities.append("6. export/master.mp4 missing or invalid; after media_qa PASS run assemble dry-run then --execute only if gates clear (assemble.py)")
    elif exp.get("too_small") or not exp.get("has_ftyp"):
        priorities.append("7. Export present but too small or missing ftyp; re-check media_qa and re-assemble if needed")
    if has_take and present > 0 and has_plan and exp.get("ok") and exp.get("has_ftyp") and not exp.get("too_small"):
        priorities.append("Basic soft signals clear. Human still verifies final master quality (picture, audio, length, continuity).")
    if not priorities:
        priorities.append("All basic soft signals clear. Run assembly_full_check.py or assembly_spotcheck_assistant.py for confirmation.")

    for p in priorities[:7]:
        print(f"- {p}")
    print()

    print("## NOTES")
    print("- Soft signals only. Human still owns the final master spot-check.")
    print(f"- For full extraction: python3 tools/assembly_full_check.py {packet}")
    print("- Do not invent media. Primary remaining human gate: python3 tools/oauth_complete_guide.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
