#!/usr/bin/env python3
"""One-stop soft guide for chapters readiness and spot-check.

Extracts existing chapters.md (or chapter lines from description/publish/metadata),
parses timestamped lines, reports count, first/last stamp, minimum gap, and flags
(missing, no_0_00, short_gap, too_few, invalid_format). Prints a copy-paste
readiness/spot-check checklist with guiding questions for presence/generation,
technical quality (0:00 first, >=10s gaps, valid stamps), alignment quality
(titles match script sections, clear), and human verification.
Soft only; no invented chapters, no writes, no API, no secrets.

Reduces sequential tool runs and decision labor on the Chapters stage (part of
metadata/publish path, ~1-4 min) that improves viewer navigation by delivering
a complete starting package. Complements chapters_generator.py, chapters_scan.py,
and chapters_description_consistency.py.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

STAMP_RE = re.compile(r"^(\d{1,2}:\d{2}(?::\d{2})?)\s+(.+)$")


def _parse_chapters(text: str) -> list[tuple[str, str]]:
    chapters = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        m = STAMP_RE.match(line)
        if m:
            chapters.append((m.group(1), m.group(2).strip()))
    return chapters


def _stamp_to_seconds(stamp: str) -> int:
    parts = stamp.split(":")
    if len(parts) == 2:
        return int(parts[0]) * 60 + int(parts[1])
    if len(parts) == 3:
        return int(parts[0]) * 3600 + int(parts[1]) * 60 + int(parts[2])
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="One-stop soft guide for chapters (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("CHAPTERS ONE-STOP GUIDE (soft; copy-paste ready; no invented chapters)")
    print(f"Packet: {packet}")
    print("Combines existing state + readiness/spot-check checklist + guiding questions + next commands.")
    print("Reduces sequential runs on the Chapters stage that improves publish package navigation.")
    print("=" * 76)
    print()

    sources = [
        packet / "chapters.md",
        packet / "description.md",
        packet / "publish.md",
        packet / "metadata_bundle.md",
    ]
    text = ""
    source_name = "none"
    for src in sources:
        if src.is_file():
            candidate = src.read_text(encoding="utf-8", errors="replace")
            if STAMP_RE.search(candidate):
                text = candidate
                source_name = src.name
                break
    if not text and (packet / "chapters.md").is_file():
        text = (packet / "chapters.md").read_text(encoding="utf-8", errors="replace")
        source_name = "chapters.md"

    chapters = _parse_chapters(text)
    print("## EXTRACTED STATE")
    print(f"- Source: {source_name}")
    print(f"- Chapter lines found: {len(chapters)}")
    flags = []
    if not chapters:
        flags.append("missing_or_unparsed")
        print("  (no timestamped chapter lines detected)")
    else:
        first = chapters[0]
        last = chapters[-1]
        print(f"  first: {first[0]} {first[1][:60]}")
        print(f"  last:  {last[0]} {last[1][:60]}")
        times = [_stamp_to_seconds(c[0]) for c in chapters]
        if times[0] != 0:
            flags.append("missing_0_00")
        gaps = [times[i] - times[i - 1] for i in range(1, len(times))]
        min_gap = min(gaps) if gaps else 0
        print(f"  min gap: {min_gap}s")
        if any(g < 10 for g in gaps):
            flags.append("short_gap_under_10s")
        if len(chapters) < 3:
            flags.append("too_few_chapters")
        if any(not c[1] or len(c[1]) < 3 for c in chapters):
            flags.append("short_or_empty_title")

    print(f"- Flags: {', '.join(flags) if flags else 'none'}")
    print()

    print("## COPY-PASTE READINESS / SPOT-CHECK CHECKLIST")
    print("Use this as a starting package. Answer the guiding questions only with real evidence.")
    print("Do not invent chapter titles or timestamps.")
    print()
    print("### 1. Presence / generation")
    print("- [ ] chapters.md present with timestamped lines, or chapters embedded in description?")
    print("  Guiding: Has chapters_generator.py been run from script.md sections? Do not invent titles.")
    print("- [ ] At least 3-6 chapters covering the video structure?")
    print()
    print("### 2. Technical quality (stamps, gaps)")
    print("- [ ] First line is exactly 0:00?")
    print("- [ ] All gaps >=10 seconds?")
    print("- [ ] Stamps are valid M:SS or H:MM:SS and increasing?")
    print("  Guiding: YouTube requires 0:00 first and reasonable spacing; short gaps may be ignored.")
    print()
    print("### 3. Alignment / quality")
    print("- [ ] Titles match script section headings or first spoken sentences?")
    print("- [ ] Titles are short, clear, operational (no weak filler)?")
    print("  Guiding: Cross-check with script.md and chapters_scan.py for consistency.")
    print()
    print("### 4. Human verification")
    print("- [ ] Chapters accurately reflect the video flow after VO/assembly?")
    print("- [ ] Ready to paste into YouTube description or chapters field?")
    print()
    print("## NEXT COMMANDS (soft)")
    p = str(packet)
    print(f"python3 tools/chapters_generator.py {p}")
    print(f"python3 tools/chapters_scan.py {p}")
    print(f"python3 tools/chapters_description_consistency.py {p}")
    print(f"python3 tools/chapter_timing_brief.py {p}")
    print("python3 tools/next_best_action.py  # or unified views")
    print()
    print("Soft only. Do not invent chapters or timestamps. Human verifies against script and final video.")
    print("Hard gates remain YouTube upload rules and chapters_scan.py signals.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
