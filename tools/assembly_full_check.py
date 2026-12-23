#!/usr/bin/env python3
"""Soft combined assembly check: extraction, presence/size/header flags, next actions.

Checks selected VO under packet vo/, cards presence (assets.md + PNGs), export/master.mp4
existence/size/header sniff, and ffmpeg on PATH.
Flags missing_vo/missing_cards/missing_export/no_ffmpeg/export_too_small/invalid_header/unreadable;
summarizes, and prints recommended next tools.
Soft only; no invented content, no writes, no execute, no secrets.
Reduces Master assembly / export inspection labor (0–15 min) that feeds the publish path.
Complements assembly_labor_action_plan.py and assembly_spotcheck_assistant.py.
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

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
        description="Soft combined assembly check: extraction, presence/size/header flags, next actions (no invent)"
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("ASSEMBLY FULL CHECK (soft; extraction + presence/size/header flags + next actions)")
    print(f"Packet: {packet}")
    print("Combines VO/cards/export extraction, presence and basic validity flags, summary, and next-tool recommendations.")
    print("Complements assembly_labor_action_plan.py and assembly_spotcheck_assistant.py. Use before publish prep or --execute.")
    print("=" * 76)
    print()

    take = find_selected_take(packet)
    planned, present = cards_status(packet)
    ff = shutil.which("ffmpeg") is not None
    export_path = packet / "export" / "master.mp4"
    exp = inspect_export(export_path)

    print("## EXTRACTED SUMMARY")
    if take:
        tsize = take.stat().st_size
        print(f"- Selected take: {take.name} ({tsize} bytes)")
    else:
        print("- Selected take: missing (expected under vo/*-take-selected.wav or .flac)")
    print(f"- Cards: planned~{planned} present~{present}")
    print(f"- ffmpeg on PATH: {'yes' if ff else 'NO'}")
    if exp.get("ok"):
        print(f"- export/master.mp4: present ({exp['size']} bytes), ftyp={'yes' if exp.get('has_ftyp') else 'NO'}")
    else:
        print(f"- export/master.mp4: {exp.get('error', 'missing or unreadable')}")
    print()

    flags = []
    if take is None:
        flags.append("missing_vo")
    if present == 0 and planned == 0:
        flags.append("missing_cards")
    elif present == 0:
        flags.append("cards_incomplete")
    if not ff:
        flags.append("no_ffmpeg")
    if not exp.get("ok"):
        flags.append("missing_export")
    else:
        if exp.get("too_small"):
            flags.append("export_too_small")
        if not exp.get("has_ftyp"):
            flags.append("invalid_header")

    print("## FLAGS")
    if flags:
        for f in flags:
            print(f"- {f}")
    else:
        print("- No strong presence/size/header flags")
    print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- labor plan: python3 tools/assembly_labor_action_plan.py {p}")
    print(f"- media QA: python3 tools/media_qa.py {p}")
    print(f"- dry-run: python3 tools/assemble.py {p}")
    if not flags or (ff and take and present > 0 and not exp.get("ok")):
        print(f"- execute only after gates PASS: python3 tools/assemble.py {p} --execute")
    print("- re-run this after changes")
    print()
    print("Human verifies final master quality (picture, audio, length). Do not invent media or treat a plan as proof of export.")
    print("Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
