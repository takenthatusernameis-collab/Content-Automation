#!/usr/bin/env python3
"""Print missing or unfilled research gaps with next-step commands.

Reads research.md and sources.md (if present), detects unfilled Source columns
or missing files, lists sample claims that need attention, and prints ready
commands. Soft only; no invented sources, no writes, no secrets.
Reduces free-form research inspection on a recurring stage that feeds the
highest-labor script work.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def extract_unfilled_rows(text: str) -> list[str]:
    """Extract table rows where Source column looks empty or placeholder."""
    if not text:
        return []
    lines = text.splitlines()
    unfilled: list[str] = []
    in_table = False
    source_col = -1
    header_seen = False
    for line in lines:
        if "|" in line and not header_seen and ("Source" in line or "source" in line):
            parts = [p.strip() for p in line.split("|")]
            for i, p in enumerate(parts):
                if "source" in p.lower() and "fill" not in p.lower():
                    source_col = i
                    in_table = True
                    header_seen = True
                    break
            continue
        if in_table and source_col >= 0 and "|" in line and not line.strip().startswith("|-"):
            parts = [p.strip() for p in line.split("|")]
            if len(parts) > source_col:
                src = parts[source_col]
                if not src or src in ("", "-", "(fill)", "fill", "TBD", "todo", "placeholder"):
                    claim = next((p for p in parts[1:] if p and p not in ("|", "")), "row")
                    unfilled.append(f"{claim[:60]} ... (source empty)")
    return unfilled


def main() -> int:
    parser = argparse.ArgumentParser(description="Research gap filler: unfilled sources + next commands (soft)")
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("RESEARCH GAP FILLER (unfilled sources + ready next commands; soft only)")
    print(f"Packet: {packet}")
    print("Soft only; no invented sources, no write.")
    print("=" * 76)
    print()

    research = packet / "research.md"
    sources = packet / "sources.md"

    if not research.is_file() and not sources.is_file():
        print("## MISSING FILES")
        print("- No research.md or sources.md")
        print()
        print("## RECOMMENDED")
        print(f"- python3 tools/research_package_starter.py {packet}")
        print(f"- then fill and python3 tools/research_labor_action_plan.py {packet}")
        return 0

    unfilled: list[str] = []
    if research.is_file():
        unfilled.extend(extract_unfilled_rows(research.read_text(encoding="utf-8", errors="replace")))
    if sources.is_file():
        unfilled.extend(extract_unfilled_rows(sources.read_text(encoding="utf-8", errors="replace")))

    if unfilled:
        print("## UNFILLED SOURCE ROWS (sample)")
        for u in unfilled[:12]:
            print(f"- {u}")
        if len(unfilled) > 12:
            print(f"- ... and {len(unfilled)-12} more")
        print()
    else:
        print("## UNFILLED")
        print("- No obvious empty Source cells detected (or files are prose-only).")
        print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- full research plan: python3 tools/research_labor_action_plan.py {p}")
    print(f"- claim table: python3 tools/claim_source_table.py {p}")
    print(f"- package starter: python3 tools/research_package_starter.py {p}")
    print(f"- claim scan after fill: python3 tools/claim_scan.py {p}")
    print()
    print("Fill only real verifiable sources. Do not invent citations.")
    print("Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
