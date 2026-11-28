#!/usr/bin/env python3
"""Print a structured human-friendly research spot-check list.

Parses existing research.md in a packet (does not rewrite or invent content).
Prints section presence, source/fact counts, and soft flags (stub status, placeholder sources,
empty facts, missing sources when spoken numbers exist) so a human can scan faster than opening
the raw file. Hard gates remain elsewhere (claim_scan.py, research_brief, apply locks).
Reduces recurring research verification minutes across future videos.
Does not call YouTube, does not encode, does not write files.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

PLACEHOLDER_PREFIXES = (
    "(add ",
    "(url",
    "todo",
    "tbd",
    "placeholder",
    "add url",
    "add a source",
    "fixture",
)


def section(text: str, heading: str) -> str:
    parts = re.split(rf"^##\s+{re.escape(heading)}\s*$", text, maxsplit=1, flags=re.M)
    if len(parts) < 2:
        return ""
    rest = re.split(r"^##\s+", parts[1], maxsplit=1, flags=re.M)[0]
    return rest.strip()


def bullets(block: str) -> list[str]:
    found = []
    for m in re.finditer(r"^-\s+(.+)$", block, re.M):
        item = m.group(1).strip()
        if item:
            found.append(item)
    return found


def is_placeholder(item: str) -> bool:
    low = item.lower().strip()
    if not low or low in ("none", "none yet", "none that require a citation", "none that require a citation."):
        return True
    return any(low.startswith(p) for p in PLACEHOLDER_PREFIXES)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Print structured research spot-check list (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}")
        return 1

    research_path = packet / "research.md"
    if not research_path.is_file():
        print(f"No research.md found in {packet}")
        print("Hard gates remain: claim_scan.py, research_brief.py.")
        return 1

    text = research_path.read_text(encoding="utf-8", errors="replace")
    print("RESEARCH SPOTCHECK ASSISTANT (structured review list; no invent, no write)")
    print(f"Packet: {packet}")
    print("Source: research.md")
    print("Hard gates remain: claim_scan.py, research_verification_checklist.py, apply locks.")
    print("Do not invent sources or treat listed URLs as verified.")
    print("=" * 70)
    print()

    flags = []
    status_match = re.search(r"Status:\s*(.+)", text, re.I)
    status = status_match.group(1).strip() if status_match else "unknown"
    print(f"Status: {status}")
    if "stub" in status.lower() or "fixture" in status.lower():
        flags.append("research_still_stub_or_fixture")

    sources_block = section(text, "Sources")
    sources = bullets(sources_block)
    real_sources = [s for s in sources if not is_placeholder(s)]
    print(f"Sources section: {len(sources)} lines ({len(real_sources)} non-placeholder)")
    for s in real_sources[:5]:
        print(f"  - {s[:100]}{'...' if len(s) > 100 else ''}")
    if not real_sources:
        flags.append("no_real_sources")
        if sources:
            flags.append("sources_are_placeholders")

    facts_block = section(text, "Facts allowed on camera")
    facts = bullets(facts_block)
    real_facts = [f for f in facts if not is_placeholder(f)]
    print(f"Facts allowed: {len(facts)} lines ({len(real_facts)} non-placeholder)")
    for f in real_facts[:3]:
        print(f"  - {f[:100]}{'...' if len(f) > 100 else ''}")
    if not real_facts:
        flags.append("no_real_facts_allowed")

    # Soft check for spoken numbers vs sources (does not parse script fully; flag if scan mentions digits)
    scan_block = section(text, "Spoken-number scan")
    if scan_block and re.search(r"\b\d+", scan_block) and "none" not in scan_block.lower():
        if not real_sources:
            flags.append("spoken_numbers_mentioned_but_no_sources")

    notes_block = section(text, "Notes")
    if notes_block and len(notes_block) < 20:
        flags.append("notes_short")

    print()
    if flags:
        print("Soft flags (human still verifies; do not invent sources):")
        for f in flags:
            print(f"  - {f}")
    else:
        print("No soft flags raised.")
    print()
    print("These flags are soft hints only. Run claim_scan.py and research_verification_checklist.py for deeper checks.")
    print("Spot-check time is reduced by scanning this list instead of the raw research.md.")
    print("Prefer operational claims over studies. See docs/production_rules.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
