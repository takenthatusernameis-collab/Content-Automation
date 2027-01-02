#!/usr/bin/env python3
"""Soft cards review assistant for focused human review on the Cards / visuals stage.

Aggregates soft signals: assets.md presence, planned card count, present/missing/tiny files,
status ready count, and flags (missing_assets, no_planned, missing_files, tiny, not_ready).
Surfaces a prioritized list of review items so a human can focus the visual quality / placement
spot-check instead of running multiple separate tools.

Soft only: no invented cards; no writes; no generation; no API.
Reduces sequential inspection + decision labor on cards review (compounding for every future packet).
Complements cards_one_stop_guide.py, cards_priority_actions.py, and cards_full_check.py.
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
        description="Soft aggregated review signals for Cards stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("CARDS REVIEW ASSISTANT (soft; focused review signals only)")
    print(f"Packet: {packet}")
    print("Aggregates assets.md planned cards, PNG presence/size/status. No invented cards.")
    print("=" * 76)
    print()

    assets_path = packet / "assets.md"
    cards = []
    source = "none"
    if assets_path.is_file():
        text = assets_path.read_text(encoding="utf-8", errors="replace")
        cards = parse_cards(text)
        source = "assets.md"

    planned = len(cards)
    present = 0
    missing = 0
    tiny = 0
    not_ready = 0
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

    flags = []
    print("## READINESS")
    print(f"- Source: {source}")
    print(f"- Planned cards: {planned}")
    print(f"- Present: {present}")
    print(f"- Missing: {missing}")
    print(f"- Tiny (<{MIN_CARD_BYTES}B): {tiny}")
    print(f"- Not ready status: {not_ready}")
    if sizes:
        print(f"- Size range: {min(sizes)}–{max(sizes)} bytes")

    if not assets_path.is_file():
        flags.append("missing_assets")
    elif planned == 0:
        flags.append("no_planned_cards")
    if missing:
        flags.append("missing_files")
    if tiny:
        flags.append("tiny_files")
    if not_ready:
        flags.append("not_ready")

    print(f"- Flags: {', '.join(flags) if flags else 'none'}")
    print()

    print("## PRIORITIZED REVIEW")
    priorities = []
    if "missing_assets" in flags:
        priorities.append("1. assets.md missing; create card table from script VISUAL beats")
    if "no_planned_cards" in flags:
        priorities.append("2. No planned card rows in assets.md; add from script VISUAL lines")
    if "missing_files" in flags:
        priorities.append(f"3. {missing} planned card file(s) missing; generate or place PNGs under packet/cards/")
    if "tiny_files" in flags:
        priorities.append(f"4. {tiny} tiny card file(s) (<{MIN_CARD_BYTES} bytes); regenerate or replace")
    if "not_ready" in flags:
        priorities.append(f"5. {not_ready} card(s) status not ready; review visual quality then mark ready")
    if not priorities:
        priorities.append("Basic soft signals clear. Focus human spot-check of visual quality (text readability, composition, high contrast, no placeholders) and placement against script beats.")

    for p in priorities[:7]:
        print(f"- {p}")
    print()

    print("## NOTES")
    print("- Soft signals only. Human still owns final visual quality, text accuracy, and beat alignment.")
    print(f"- For one-stop checklist: python3 tools/cards_one_stop_guide.py {packet}")
    print(f"- For full check: python3 tools/cards_full_check.py {packet}")
    print("- Do not invent cards or commit PNGs. Primary remaining human gate: python3 tools/oauth_complete_guide.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
