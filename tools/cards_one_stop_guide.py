#!/usr/bin/env python3
"""One-stop soft guide for cards / visuals readiness and spot-check.

Extracts planned cards from assets.md (beat, need, type, file, status), local PNG
presence/size, and flags missing/tiny/not-ready. Prints a copy-paste readiness/spot-check
checklist with guiding questions for assets.md completeness, generation, visual quality
(text/composition/timing), placement against script, and human verification.
Soft only; no invented cards, no writes, no generation, no API, no secrets.

Reduces sequential tool runs and decision labor on the Cards / visuals stage (0–5 min)
that feeds the assembly path by delivering a complete starting package.
Complements cards_full_check.py and cards_labor_action_plan.py.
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
        description="One-stop soft guide for cards / visuals (no invent, no write, no generate)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("CARDS ONE-STOP GUIDE (soft; copy-paste ready; no invented cards)")
    print(f"Packet: {packet}")
    print("Combines existing state + readiness/spot-check checklist + guiding questions + next commands.")
    print("Reduces sequential runs on the Cards / visuals stage that feeds the assembly path.")
    print("=" * 76)
    print()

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
    sizes = []
    details = []

    for c in cards:
        dest = packet / c["file"]
        size = 0
        exists = dest.is_file()
        if exists:
            present += 1
            size = dest.stat().st_size
            sizes.append(size)
            if size < MIN_CARD_BYTES:
                tiny += 1
        else:
            missing += 1
        if c["status"] != "ready":
            not_ready += 1
        details.append((c, exists, size))

    print("## EXTRACTED STATE")
    if not assets_path.is_file():
        print("- assets.md: missing")
    else:
        print(f"- Planned cards from assets.md: {planned}")
        print(f"- Present on disk: {present}")
        print(f"- Missing files: {missing}")
        print(f"- Status not ready: {not_ready}")
        print(f"- Tiny files (<{MIN_CARD_BYTES} bytes): {tiny}")
        if sizes:
            print(f"- Size range: {min(sizes)}–{max(sizes)} bytes")
        if details:
            print("- Sample details:")
            for c, exists, size in details[:5]:
                status_note = "present" if exists else "MISSING"
                size_note = f" ({size} bytes)" if exists else ""
                print(f"  - {c['file']}: {status_note}{size_note}, status={c['status']}, beat={c['beat']}")
            if len(details) > 5:
                print(f"  - ... and {len(details) - 5} more")
    print()

    print("## CARDS / VISUALS CHECKLIST (paste into notes; fill only with real observations)")
    print()
    print("# Cards readiness and spot-check notes")
    print()
    print("## 1. assets.md completeness")
    print("- assets.md present with card table: [yes/no]")
    print("  Guiding questions:")
    print("  - Are VISUAL beats from the script captured as card rows?")
    print("  - Do file paths start with cards/ and match expected names?")
    if not assets_path.is_file() or planned == 0:
        print("  - Current state flagged incomplete.")
    print()
    print("## 2. Generation and presence")
    print("- Planned cards present as non-tiny PNGs: [yes/no]")
    print("  Guiding questions:")
    print("  - Are all planned files under packet/cards/ with size > 1000 bytes?")
    print("  - Has card_generator.py been run (inspect-only then generate) if missing?")
    if missing or tiny:
        print("  - Current state flagged missing or tiny files.")
    print()
    print("## 3. Status and readiness")
    print("- Status column marked ready after confirmation: [yes/no]")
    print("  Guiding questions:")
    print("  - Are generated cards visually correct (text readable, composition clean)?")
    print("  - Does status match actual presence?")
    if not_ready:
        print("  - Current state has not-ready status.")
    print()
    print("## 4. Visual quality and placement")
    print("- Text, composition, timing approved: [yes after human review]")
    print("  Guiding questions:")
    print("  - Is on-card text accurate, short, and high-contrast?")
    print("  - Do cards match script VISUAL lines and beat timing?")
    print("  - Are they free of placeholders or low-quality generation artifacts?")
    print()
    print("## 5. Human verification")
    print("- Cards quality approved for assembly: [yes]")
    print("- Ready to advance: [only after human confirmation]")
    print()

    print("## SOFT READINESS HINTS")
    print("- Do not invent cards, commit PNGs, or treat a report as proof of visual readiness.")
    print("- Hard generation remains in card_generator.py (do not commit outputs).")
    print("- Primary remaining step is still the human OAuth while STALL_OAUTH_IDLE.")
    print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- full check: python3 tools/cards_full_check.py {p}")
    print(f"- labor plan: python3 tools/cards_labor_action_plan.py {p}")
    print(f"- structured list: python3 tools/assets_spotcheck_assistant.py {p}")
    print(f"- inspect only: python3 tools/card_generator.py {p} --inspect-only")
    if missing or not_ready or tiny or not assets_path.is_file():
        print(f"- generate if needed: python3 tools/card_generator.py {p}")
    print(f"- or single next: python3 tools/next_best_action.py {p}")
    print()
    print("Fill the checklist only with real observations after generation or inspection.")
    print("Do not invent cards or commit PNGs. Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
