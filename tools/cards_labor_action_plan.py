#!/usr/bin/env python3
"""Print a prioritized action plan for the cards / visuals stage.

Parses assets.md for planned cards, checks local PNG presence and basic soft flags
(missing files, status not ready, tiny files), and produces a prioritized soft action
plan with concrete actions and recommended next commands.
So a human can address visual readiness faster than reading the full spotcheck list.
Hard generation remains in card_generator.py. Does not invent cards, write files, or commit PNGs.
Reduces recurring cards / visuals review minutes across future videos.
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
        description="Prioritized soft action plan for cards / visuals stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("CARDS LABOR ACTION PLAN (soft prioritized flags + actions; cards / visuals stage)")
    print(f"Packet: {packet}")
    print("Sources: assets.md card table + local PNG presence/size soft checks.")
    print("Soft only; no invent, no write. Hard generation remains in card_generator.py. Never commits PNGs.")
    print("Do not invent cards or treat a report as a pass.")
    print("=" * 76)
    print()

    assets_path = packet / "assets.md"
    if not assets_path.is_file():
        print("Soft flags: missing_assets_md")
        print()
        print("## PRIORITIZED ACTIONS (highest priority first; soft only)")
        print("- assets.md missing")
        print("  Action: run tools/asset_brief.py to generate from script VISUAL lines or create assets.md manually.")
        print()
        print("## RECOMMENDED NEXT (copy-paste ready)")
        p = str(packet)
        print(f"- generate brief: python3 tools/asset_brief.py {p}")
        print(f"- structured list: python3 tools/assets_spotcheck_assistant.py {p}")
        print()
        print("These targets reduce free-form assets inspection time. Prefer concrete actions.")
        print("Soft only; human still verifies. Hard generation remains in card_generator.py.")
        return 0

    text = assets_path.read_text(encoding="utf-8", errors="replace")
    cards = parse_cards(text)
    print(f"Planned cards: {len(cards)}")
    print()

    missing_files = 0
    not_ready = 0
    size_issues = 0
    present_count = 0
    for c in cards:
        dest = packet / c["file"]
        present = dest.is_file()
        if present:
            present_count += 1
            size = dest.stat().st_size
            if size < 1000:
                size_issues += 1
        else:
            missing_files += 1
        if c["status"] != "ready":
            not_ready += 1

    flags = []
    priority_items = []

    if not cards:
        flags.append("no_planned_cards")
        priority_items.append((3, "no_planned_cards", "No card rows parsed from assets.md"))
    if missing_files:
        flags.append(f"missing_card_files ({missing_files})")
        priority_items.append((3, "missing_card_files", f"Missing {missing_files} planned card PNG(s)"))
    if not_ready:
        flags.append(f"status_not_ready ({not_ready})")
        priority_items.append((2, "status_not_ready", f"{not_ready} card(s) not marked ready"))
    if size_issues:
        flags.append(f"tiny_card_files ({size_issues})")
        priority_items.append((1, "tiny_card_files", f"{size_issues} tiny PNG file(s) (<1000 bytes)"))

    flag_str = ", ".join(flags) if flags else "none"
    print(f"Soft flags: {flag_str}")
    print(f"Present on disk: {present_count}/{len(cards)}")
    print()

    print("## PRIORITIZED ACTIONS (highest priority first; soft only)")
    if priority_items:
        priority_items.sort(key=lambda x: -x[0])
        for prio, kind, desc in priority_items[:6]:
            print(f"- {desc}")
            if kind == "missing_card_files":
                print("  Action: generate missing card PNGs via card_generator.py (do not commit) or confirm assets.md mappings.")
            elif kind == "no_planned_cards":
                print("  Action: review assets.md for card table or run asset_brief.py from script VISUAL lines.")
            elif kind == "status_not_ready":
                print("  Action: update status column in assets.md to ready after confirming files, or regenerate.")
            elif kind == "tiny_card_files":
                print("  Action: inspect tiny PNGs; regenerate if corrupted or placeholder.")
            else:
                print("  Action: review assets.md and local cards/ directory.")
    else:
        print("- No strong soft flags. Cards report ready. Focus on human confirmation of visual quality.")
    print()

    print("## RECOMMENDED NEXT (copy-paste ready)")
    p = str(packet)
    print(f"- structured list: python3 tools/assets_spotcheck_assistant.py {p}")
    print(f"- inspect only: python3 tools/card_generator.py {p} --inspect-only")
    print(f"- generate if needed: python3 tools/card_generator.py {p}")
    print()
    print("These targets reduce free-form cards / visuals inspection time. Prefer concrete actions.")
    print("Soft only; human still verifies. Hard generation remains in card_generator.py. Prefer the human OAuth step for publish once local gates pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
