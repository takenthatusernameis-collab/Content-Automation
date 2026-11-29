#!/usr/bin/env python3
"""Print a structured assets / cards spot-check list.

Parses existing assets.md (does not rewrite or invent content).
Prints planned cards, checks local PNG presence and basic size soft flags,
so a human can confirm visual readiness faster than manual inspection.
Hard gates remain in card_generator.py --inspect-only / media_qa.
Does not generate cards, does not commit PNGs, does not call YouTube.
Reduces recurring cards/visuals review minutes across future videos.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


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
        description="Print structured assets/cards spot-check (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}")
        return 1

    assets_path = packet / "assets.md"
    print("ASSETS SPOTCHECK ASSISTANT (structured review list; no invent, no write)")
    print(f"Packet: {packet}")
    print("Checks planned cards from assets.md and local PNG presence. Hard gates remain elsewhere.")
    print("Do not invent cards or mark ready without files.")
    print("=" * 70)
    print()

    if not assets_path.is_file():
        print("  [MISSING] assets.md")
        print()
        print("Soft flags:")
        print("  - missing_assets_md")
        print()
        print("Run tools/asset_brief.py to generate from script VISUAL lines.")
        return 0

    text = assets_path.read_text(encoding="utf-8", errors="replace")
    cards = parse_cards(text)
    print(f"Planned cards in assets.md: {len(cards)}")
    print()

    if not cards:
        print("  No card rows parsed (placeholder or empty table).")
        print()
        print("Soft flags:")
        print("  - no_planned_cards")
        print()
        return 0

    missing_files = 0
    not_ready = 0
    size_issues = 0
    for c in cards:
        dest = packet / c["file"]
        present = dest.is_file()
        status_flag = ""
        if c["status"] != "ready":
            status_flag = " status_not_ready"
            not_ready += 1
        if not present:
            print(f"  [MISSING] {c['file']} ({c['beat']}){status_flag}")
            missing_files += 1
        else:
            size = dest.stat().st_size
            size_note = ""
            if size < 1000:
                size_note = " tiny_file"
                size_issues += 1
            print(f"  [present] {c['file']} ({size} bytes){status_flag}{size_note}")

    print()
    flags = []
    if missing_files:
        flags.append(f"missing_card_files ({missing_files})")
    if not_ready:
        flags.append(f"status_not_ready ({not_ready})")
    if size_issues:
        flags.append(f"tiny_card_files ({size_issues})")
    if flags:
        print("Soft flags (human still verifies; do not invent files):")
        for f in flags:
            print(f"  - {f}")
    else:
        print("No soft flags raised (all planned cards present and marked ready).")
    print()
    print("These flags are soft hints only. Use tools/card_generator.py --inspect-only for size/dims.")
    print("Spot-check time is reduced by scanning this list instead of manual cards/ inspection.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
