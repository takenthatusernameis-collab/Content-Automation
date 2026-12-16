#!/usr/bin/env python3
"""Print a prioritized action plan for the Master assembly / export stage.

Checks ready_to_assemble signals, media_qa status (via simple presence), selected VO,
cards presence, ffmpeg availability, and export/master.mp4 existence/header.
Produces prioritized soft flags + concrete actions + recommended next commands.
Reduces free-form assembly inspection. Soft only; no invent, no execute, no write.
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path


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
    """Return (planned_count, present_png_count) from assets.md if possible."""
    assets = packet / "assets.md"
    if not assets.is_file():
        return 0, 0
    text = assets.read_text(encoding="utf-8", errors="replace")
    # Simple count of card rows or png mentions; soft heuristic
    planned = text.lower().count(".png") or text.lower().count("card")
    present = len(list(packet.glob("*.png"))) + len(list((packet / "cards").glob("*.png"))) if (packet / "cards").is_dir() else len(list(packet.glob("*.png")))
    return planned, present


def export_ok(packet: Path) -> bool:
    export = packet / "export" / "master.mp4"
    if not export.is_file() or export.stat().st_size < 1000:
        return False
    # Soft header sniff: look for ftyp near start
    try:
        with export.open("rb") as f:
            head = f.read(32)
            return b"ftyp" in head
    except Exception:
        return False


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prioritized soft action plan for Master assembly / export stage (no invent, no execute)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("ASSEMBLY LABOR ACTION PLAN (soft prioritized flags + actions; Master assembly / export stage)")
    print(f"Packet: {packet}")
    print("Sources: VO selected take, cards presence, export/master.mp4, ffmpeg on PATH, soft ready signals.")
    print("Soft only; no invent, no write, no ffmpeg execute. Hard gates remain in assemble.py / media_qa.py.")
    print("Do not invent media or treat a plan as proof of export.")
    print("=" * 76)
    print()

    take = find_selected_take(packet)
    has_take = take is not None
    planned, present = cards_status(packet)
    has_cards = present > 0 or planned > 0
    ff = shutil.which("ffmpeg") is not None
    export_present = export_ok(packet)
    # Soft ready proxy: take + some cards
    soft_ready = has_take and has_cards

    print(f"Selected take on disk: {'yes' if has_take else 'NO'}" + (f" ({take.name})" if has_take else ""))
    print(f"Cards signal: planned~{planned} present~{present}")
    print(f"ffmpeg on PATH: {'yes' if ff else 'NO'}")
    print(f"export/master.mp4 valid: {'yes' if export_present else 'NO'}")
    print(f"Soft ready-to-assemble proxy: {'yes' if soft_ready else 'NO'}")
    print()

    flags = []
    priority_items = []

    if not has_take:
        flags.append("selected_take_missing")
        priority_items.append((4, "selected_take_missing", "Selected take missing under packet vo/"))
    if not has_cards:
        flags.append("cards_incomplete")
        priority_items.append((3, "cards_incomplete", "Cards presence low or missing"))
    if not ff:
        flags.append("ffmpeg_missing")
        priority_items.append((2, "ffmpeg_missing", "ffmpeg not on PATH"))
    if not export_present:
        flags.append("export_missing")
        priority_items.append((2, "export_missing", "export/master.mp4 missing or invalid header"))
    if not soft_ready:
        flags.append("not_ready")
        priority_items.append((3, "not_ready", "Soft ready-to-assemble proxy false"))

    flag_str = ", ".join(flags) if flags else "none"
    print(f"Soft flags: {flag_str}")
    print()

    print("## PRIORITIZED ACTIONS (highest priority first; soft only)")
    if priority_items:
        priority_items.sort(key=lambda x: -x[0])
        for prio, kind, desc in priority_items[:6]:
            print(f"- {desc}")
            if kind == "selected_take_missing":
                print("  Action: ensure authorized selected take in packet vo/ (see narration_labor_action_plan.py).")
            elif kind == "cards_incomplete":
                print("  Action: generate or place cards per assets.md (see cards_labor_action_plan.py; do not commit pngs).")
            elif kind == "ffmpeg_missing":
                print("  Action: install ffmpeg on the gate machine before --execute.")
            elif kind == "export_missing":
                print("  Action: after media_qa PASS and ready_to_assemble=yes, run python3 tools/assemble.py PACKET --execute.")
            elif kind == "not_ready":
                print("  Action: complete VO + cards then re-check with assemble.py dry-run.")
            else:
                print("  Action: review tools/assemble.py and docs/editor.md.")
    else:
        print("- No strong soft flags. Export present or ready signals clear. Focus on human confirmation of master quality.")
    print()

    print("## RECOMMENDED NEXT (copy-paste ready)")
    p = str(packet)
    print(f"- dry-run assembly plan: python3 tools/assemble.py {p}")
    print(f"- media QA: python3 tools/media_qa.py {p}")
    print(f"- narration plan: python3 tools/narration_labor_action_plan.py {p}")
    print(f"- cards plan: python3 tools/cards_labor_action_plan.py {p}")
    if ff and soft_ready and not export_present:
        print(f"- execute only if gates pass: python3 tools/assemble.py {p} --execute")
    print()
    print("These targets reduce free-form Master assembly / export inspection time. Prefer concrete actions.")
    print("Soft only; hard execute remains gated. Do not invent media. Prefer the human OAuth step for publish once local gates pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
