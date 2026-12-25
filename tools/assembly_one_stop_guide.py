#!/usr/bin/env python3
"""One-stop soft guide for Master assembly / export readiness and spot-check.

Extracts selected VO presence/size, cards planned/present, ffmpeg availability,
and export/master.mp4 status/size/header. Prints a copy-paste readiness/spot-check
checklist with guiding questions for VO+cards readiness, dry-run, execute conditions,
master quality (picture/audio/length), and human verification.
Soft only; no invented media, no writes, no execute, no API, no secrets.

Reduces sequential tool runs and decision labor on the Master assembly / export
stage (0–15 min) that feeds the publish path by delivering a complete starting
package. Complements assembly_full_check.py and assembly_labor_action_plan.py.
"""

from __future__ import annotations

import argparse
import shutil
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
        description="One-stop soft guide for Master assembly / export (no invent, no write, no execute)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("ASSEMBLY ONE-STOP GUIDE (soft; copy-paste ready; no invented media)")
    print(f"Packet: {packet}")
    print("Combines existing state + readiness/spot-check checklist + guiding questions + next commands.")
    print("Reduces sequential runs on the Master assembly / export stage that feeds the publish path.")
    print("=" * 76)
    print()

    take = find_selected_take(packet)
    planned, present = cards_status(packet)
    ff = shutil.which("ffmpeg") is not None
    export_path = packet / "export" / "master.mp4"
    exp = inspect_export(export_path)

    print("## EXTRACTED STATE")
    if take:
        size = take.stat().st_size
        print(f"- Selected take: {take.name} ({size} bytes)")
        if size < MIN_TAKE_BYTES:
            print(f"  (tiny: under {MIN_TAKE_BYTES} bytes)")
    else:
        print("- Selected take: missing (expected under vo/*-take-selected.wav or .flac)")
    print(f"- Cards: planned~{planned} present~{present}")
    print(f"- ffmpeg on PATH: {'yes' if ff else 'NO'}")
    if exp.get("ok"):
        print(f"- export/master.mp4: present ({exp['size']} bytes), ftyp={'yes' if exp.get('has_ftyp') else 'NO'}")
        if exp.get("too_small"):
            print(f"  (too small: under {MIN_EXPORT_BYTES} bytes)")
    else:
        print(f"- export/master.mp4: {exp.get('error', 'missing or unreadable')}")
    print()

    print("## ASSEMBLY / EXPORT CHECKLIST (paste into notes; fill only with real observations)")
    print()
    print("# Assembly readiness and spot-check notes")
    print()
    print("## 1. VO and cards readiness")
    print("- Selected take present and usable: [yes/no]")
    print("  Guiding questions:")
    print("  - Is the take under packet vo/ with correct name and reasonable size?")
    print("  - Are planned cards present as PNGs (or generated per assets.md)?")
    if take is None or present == 0:
        print("  - Current state flagged incomplete.")
    print()
    print("## 2. Environment and dry-run")
    print("- ffmpeg available and dry-run succeeds: [yes after assemble.py]")
    print("  Guiding questions:")
    print("  - Is ffmpeg on PATH?")
    print("  - Does python3 tools/assemble.py PACKET print READY_TO_ENCODE without errors?")
    if not ff:
        print("  - ffmpeg missing.")
    print()
    print("## 3. Execute conditions")
    print("- Gates PASS before --execute: [yes]")
    print("  Guiding questions:")
    print("  - Has media_qa.py reported PASS?")
    print("  - Is ready_to_assemble confirmed?")
    print("  - Will the run produce a valid master with ftyp, correct resolution, and duration?")
    print()
    print("## 4. Master quality")
    print("- Picture, audio, and length approved: [yes after human review]")
    print("  Guiding questions:")
    print("  - Does the master show clean cards, correct pacing, and clear VO?")
    print("  - Is length within format.md targets and free of truncation/clipping?")
    print("  - Header/size valid (ftyp present, not tiny)?")
    print()
    print("## 5. Human verification")
    print("- Master quality approved for upload prep: [yes]")
    print("- Ready to advance: [only after human confirmation]")
    print()

    print("## SOFT READINESS HINTS")
    print("- Do not invent media, treat a dry-run plan as an export, or force-add ignored files.")
    print("- Hard execute remains gated behind media_qa PASS and ready_to_assemble=yes.")
    print("- Primary remaining step is still the human OAuth while STALL_OAUTH_IDLE.")
    print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- full check: python3 tools/assembly_full_check.py {p}")
    print(f"- labor plan: python3 tools/assembly_labor_action_plan.py {p}")
    print(f"- dry-run: python3 tools/assemble.py {p}")
    print(f"- media QA: python3 tools/media_qa.py {p}")
    if ff and take and present > 0 and not exp.get("ok"):
        print(f"- execute only after gates PASS: python3 tools/assemble.py {p} --execute")
    print(f"- or single next: python3 tools/next_best_action.py {p}")
    print()
    print("Fill the checklist only with real observations after a dry-run or master exists.")
    print("Do not invent media. Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
