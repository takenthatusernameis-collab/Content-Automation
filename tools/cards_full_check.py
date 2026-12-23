#!/usr/bin/env python3
"""Soft combined cards check: extraction, presence/size/status flags, next actions.

Parses assets.md for planned cards, checks local PNG presence, size, and status.
Flags missing_assets/no_planned/missing_files/not_ready/tiny; summarizes, and prints recommended next tools.
Soft only; no invented content, no writes, no generation.
Reduces cards / visuals inspection labor (0–5 min) that feeds the assembly path.
Complements cards_labor_action_plan.py and assets_spotcheck_assistant.py.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

MIN_CARD_BYTES = 1000


def parse_cards(text: str) -> list[dict[str, str]]:
    cards: list[dict[str, str]] = []
    block_parts = re.split(r"^##[ \t]+Cards[ \t]*$", text, maxsplit=1, flags=re.M)
    table = text if len(block_parts) < 2 else re.split(r"^##[ \t]+", block_parts[1], maxsplit=1, flags=re.M)[0]
    for ln in table.splitlines():
        if not ln.startswith("|"):
            continue
        cells = [c.strip() for c in ln.strip("|").split("|")]
        if len(cells) < 6:
            continue
        beat, need, typ, file_cell, source, status = cells[:6]
        if beat.lower() in {"beat", ""}:
            continue
        if set(beat) <= {"-", ":"}:
            continue
        fname = file_cell.strip("`").strip()
        if not fname.startswith("cards/"):
            continue
        cards.append({
            "beat": beat,
            "need": need,
            "type": typ.lower(),
            "file": fname,
            "source": source,
            "status": status.lower(),
        })
    return cards


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft combined cards check: extraction, presence/size/status flags, next actions (no invent)"
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("CARDS FULL CHECK (soft; extraction + presence/size/status flags + next actions)")
    print(f"Packet: {packet}")
    print("Combines planned card extraction from assets.md, local PNG presence/size/status flags, summary, and next-tool recommendations.")
    print("Complements cards_labor_action_plan.py and assets_spotcheck_assistant.py. Use before assembly or card generation.")
    print("=" * 76)
    print()

    assets_path = packet / "assets.md"
    if not assets_path.is_file():
        print("## EXTRACTED SUMMARY")
        print("- assets.md: missing")
        print()
        print("## FLAGS")
        print("- missing_assets")
        print()
        print("## RECOMMENDED NEXT")
        p = str(packet)
        print(f"- generate brief: python3 tools/asset_brief.py {p}")
        print(f"- labor plan: python3 tools/cards_labor_action_plan.py {p}")
        print("- re-run this after assets.md exists")
        print()
        print("Human verifies visual quality. Do not invent cards or commit PNGs.")
        print("Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
        return 0

    text = assets_path.read_text(encoding="utf-8", errors="replace")
    cards = parse_cards(text)
    planned = len(cards)
    present = 0
    missing = 0
    not_ready = 0
    tiny = 0
    sizes = []

    for c in cards:
        dest = packet / c["file"]
        if dest.is_file():
            present += 1
            size = dest.stat().st_size
            sizes.append(size)
            if size < MIN_CARD_BYTES:
                tiny += 1
        else:
            missing += 1
        if c["status"] != "ready":
            not_ready += 1

    print("## EXTRACTED SUMMARY")
    print(f"- Planned cards: {planned}")
    print(f"- Present on disk: {present}")
    print(f"- Missing files: {missing}")
    print(f"- Status not ready: {not_ready}")
    print(f"- Tiny files (<{MIN_CARD_BYTES} bytes): {tiny}")
    if sizes:
        print(f"- Size range: {min(sizes)}–{max(sizes)} bytes")
    print()

    flags = []
    if planned == 0:
        flags.append("no_planned_cards")
    if missing:
        flags.append(f"missing_files ({missing})")
    if not_ready:
        flags.append(f"not_ready ({not_ready})")
    if tiny:
        flags.append(f"tiny ({tiny})")

    print("## FLAGS")
    if flags:
        for f in flags:
            print(f"- {f}")
    else:
        print("- No strong presence/size/status flags")
    print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- labor plan: python3 tools/cards_labor_action_plan.py {p}")
    print(f"- structured list: python3 tools/assets_spotcheck_assistant.py {p}")
    print(f"- inspect only: python3 tools/card_generator.py {p} --inspect-only")
    if missing or not_ready or tiny:
        print(f"- generate if needed: python3 tools/card_generator.py {p}")
    print("- re-run this after changes")
    print()
    print("Human verifies final visual quality (text, composition, timing). Do not invent cards or treat a report as proof of readiness.")
    print("Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
