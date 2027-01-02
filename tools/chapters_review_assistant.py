#!/usr/bin/env python3
"""Soft chapters review assistant for focused human review on the Chapters stage.

Aggregates soft signals: chapters source presence, parsed timestamped line count,
first stamp, min gap, and flags (missing, no_0_00, short_gap, too_few/too_many,
short_or_empty_title, placeholder). Surfaces a prioritized list of review items
so a human can focus the navigation/alignment spot-check instead of running
multiple separate tools.

Soft only: no invented chapters or timestamps; no writes; no generation; no API.
Reduces sequential inspection + decision labor on chapters review (compounding for every future packet).
Complements chapters_one_stop_guide.py, chapters_priority_actions.py, and chapters_scan.py.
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


def _is_placeholder(title: str) -> bool:
    low = title.lower()
    return any(k in low for k in ("placeholder", "todo", "tbd", "untitled", "chapter", "add ", "(add"))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft aggregated review signals for Chapters stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("CHAPTERS REVIEW ASSISTANT (soft; focused review signals only)")
    print(f"Packet: {packet}")
    print("Aggregates chapters presence, count, stamps, gaps, titles. No invented chapters.")
    print("=" * 76)
    print()

    sources = [
        packet / "chapters.md",
        packet / "description.md",
        packet / "publish.md",
        packet / "metadata_bundle.md",
    ]
    text = ""
    source = "none"
    for src in sources:
        if src.is_file():
            candidate = src.read_text(encoding="utf-8", errors="replace")
            if STAMP_RE.search(candidate):
                text = candidate
                source = src.name
                break
    if not text and (packet / "chapters.md").is_file():
        text = (packet / "chapters.md").read_text(encoding="utf-8", errors="replace")
        source = "chapters.md"

    chapters = _parse_chapters(text)
    flags = []
    print("## READINESS")
    print(f"- Source: {source}")
    print(f"- Chapter lines: {len(chapters)}")

    if not chapters:
        flags.append("missing_or_unparsed")
        print("- First/last: n/a")
        print("- Min gap: n/a")
    else:
        first_stamp, first_title = chapters[0]
        last_stamp, last_title = chapters[-1]
        print(f"- First: {first_stamp} {first_title[:50]}")
        print(f"- Last: {last_stamp} {last_title[:50]}")
        times = [_stamp_to_seconds(c[0]) for c in chapters]
        if times and times[0] != 0:
            flags.append("missing_0_00")
        gaps = [times[i] - times[i - 1] for i in range(1, len(times))] if len(times) > 1 else []
        min_gap = min(gaps) if gaps else 0
        print(f"- Min gap: {min_gap}s")
        if any(g < 10 for g in gaps):
            flags.append("short_gap_under_10s")
        if len(chapters) < 3:
            flags.append("too_few")
        if len(chapters) > 12:
            flags.append("too_many")
        if any(not c[1] or len(c[1]) < 3 for c in chapters):
            flags.append("short_or_empty_title")
        if any(_is_placeholder(c[1]) for c in chapters):
            flags.append("placeholder_title")

    print(f"- Flags: {', '.join(flags) if flags else 'none'}")
    print()

    print("## PRIORITIZED REVIEW")
    priorities = []
    if "missing_or_unparsed" in flags:
        priorities.append("1. Missing or unparsed chapter lines; generate via chapters_generator.py or place timestamped lines in chapters.md")
    if "missing_0_00" in flags:
        priorities.append("2. First stamp is not 0:00; YouTube requires starting at 0:00")
    if "short_gap_under_10s" in flags:
        priorities.append("3. One or more gaps under 10s; YouTube may ignore short gaps")
    if "too_few" in flags:
        priorities.append("4. Fewer than 3 chapters; expand coverage of major sections")
    if "too_many" in flags:
        priorities.append("5. More than 12 chapters; trim for clearer navigation")
    if "short_or_empty_title" in flags:
        priorities.append("6. One or more titles short or empty; make titles clear and specific")
    if "placeholder_title" in flags:
        priorities.append("7. Placeholder or weak titles detected; replace with operational section names")
    if not priorities:
        priorities.append("Basic soft signals clear. Focus human alignment of titles to script sections and final video flow.")

    for p in priorities[:7]:
        print(f"- {p}")
    print()

    print("## NOTES")
    print("- Soft signals only. Human still owns final titles, timestamps, and alignment to the video.")
    print(f"- For one-stop checklist: python3 tools/chapters_one_stop_guide.py {packet}")
    print(f"- For detailed scan: python3 tools/chapters_scan.py {packet}")
    print("- Do not invent chapters or timestamps. Primary remaining human gate: python3 tools/oauth_complete_guide.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
