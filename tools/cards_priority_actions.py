#!/usr/bin/env python3
"""Prioritized Cards-stage action list that aggregates soft signals.

Parses assets.md for planned cards, checks local PNG presence, size,
and status. Outputs a ranked list of the top 3–5 highest-leverage next
actions with the exact tool command to run.

Soft only: no invented cards, no writes, no generation, no API, no secrets.
Reduces decision labor on the Cards / visuals stage (0–5 min) that feeds
the assembly path by collapsing multiple sequential checks into one
prioritized package.
Complements cards_one_stop_guide.py and cards_labor_action_plan.py.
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
        description="Prioritized soft action list for the Cards stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    assets_path = packet / "assets.md"
    cards = []
    if assets_path.is_file():
        text = assets_path.read_text(encoding="utf-8", errors="replace")
        cards = parse_cards(text)

    planned = len(cards)
    present = 0
    missing = 0
    not_ready = 0
    tiny = 0

    for c in cards:
        dest = packet / c["file"]
        exists = dest.is_file()
        size = dest.stat().st_size if exists else 0
        if exists:
            present += 1
            if size < MIN_CARD_BYTES:
                tiny += 1
        else:
            missing += 1
        if c["status"] != "ready":
            not_ready += 1

    print("CARDS PRIORITY ACTIONS (soft ranked list; no invented cards)")
    print(f"Packet: {packet}")
    print("Aggregates assets.md planned cards, PNG presence/size, and status.")
    print("Reduces sequential check + decision labor on the Cards stage that feeds assembly.")
    print("=" * 76)
    print()

    actions: list[tuple[int, str, str]] = []  # (priority, description, tool)

    if not assets_path.is_file():
        actions.append((100, "No assets.md — create card table from script VISUAL beats", "python3 tools/cards_one_stop_guide.py"))
    elif planned == 0:
        actions.append((95, "assets.md present but no card rows — add planned cards from script", "python3 tools/cards_one_stop_guide.py"))

    if missing > 0:
        actions.append((90, f"{missing} planned card file(s) missing — generate or place PNGs", "python3 tools/card_generator.py"))
    if tiny > 0:
        actions.append((85, f"{tiny} tiny card file(s) (<{MIN_CARD_BYTES} bytes) — regenerate or replace", "python3 tools/card_generator.py"))
    if not_ready > 0:
        actions.append((70, f"{not_ready} card(s) status not ready — review and mark ready after visual check", "python3 tools/cards_labor_action_plan.py"))
    if planned > 0 and present < planned:
        actions.append((60, f"Only {present}/{planned} cards present — complete generation", "python3 tools/card_generator.py"))

    if planned > 0 and missing == 0 and tiny == 0 and not_ready == 0:
        actions.append((10, "Soft flags clear; confirm human spot-check of visual quality then proceed to assembly", "python3 tools/cards_one_stop_guide.py"))

    # Sort by priority descending, take top 5
    actions.sort(key=lambda x: -x[0])
    top = actions[:5]

    print("## TOP PRIORITY ACTIONS (highest leverage first)")
    if not top:
        print("- No major soft flags. Focus on human confirmation of visual quality.")
        print(f"  next: python3 tools/cards_labor_action_plan.py {packet}")
    else:
        for i, (_, desc, tool) in enumerate(top, 1):
            print(f"{i}. {desc}")
            print(f"   next: {tool} {packet}")
    print()

    print("## RECOMMENDED FULL PATH")
    print(f"- one-stop starter: python3 tools/cards_one_stop_guide.py {packet}")
    print(f"- labor plan: python3 tools/cards_labor_action_plan.py {packet}")
    print(f"- full check: python3 tools/cards_full_check.py {packet}")
    print(f"- generator: python3 tools/card_generator.py {packet}")
    print()
    print("Soft only. Do not invent cards or commit PNGs. Primary remaining human gate remains OAuth secrets while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
