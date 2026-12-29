#!/usr/bin/env python3
"""Prioritized Chapters-stage action list that aggregates soft signals.

Looks for chapters.md or timestamped lines in description/publish/metadata.
Reports presence, count, first stamp, min gap, and soft flags (missing,
no_0_00, short_gap, too_few, short_title, invalid). Outputs a ranked list
of the top 3–5 highest-leverage next actions with the exact tool command to run.

Soft only: no invented chapters, timestamps, or titles, no writes, no generation,
no API, no secrets. Reduces decision labor on the Chapters stage (1–4 min)
that improves viewer navigation by collapsing multiple sequential checks
into one prioritized package.
Complements chapters_one_stop_guide.py.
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
        description="Prioritized soft action list for the Chapters stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    sources = [
        packet / "chapters.md",
        packet / "description.md",
        packet / "publish.md",
        packet / "metadata_bundle.md",
    ]
    text = ""
    source_name = "none"
    has_chapters_file = (packet / "chapters.md").is_file()
    for src in sources:
        if src.is_file():
            candidate = src.read_text(encoding="utf-8", errors="replace")
            if STAMP_RE.search(candidate):
                text = candidate
                source_name = src.name
                break
    if not text and has_chapters_file:
        text = (packet / "chapters.md").read_text(encoding="utf-8", errors="replace")
        source_name = "chapters.md"

    chapters = _parse_chapters(text)
    script_path = packet / "script.md"
    has_script = script_path.is_file()

    print("CHAPTERS PRIORITY ACTIONS (soft ranked list; no invented chapters or timestamps)")
    print(f"Packet: {packet}")
    print("Aggregates chapters presence, stamp quality, gap, count, and soft flags.")
    print("Reduces sequential check + decision labor on the Chapters stage that improves publish package navigation.")
    print("=" * 76)
    print()

    actions: list[tuple[int, str, str]] = []  # (priority, description, tool)

    if not has_script:
        actions.append((100, "script.md missing — cannot generate chapter estimates from sections; apply script first", "python3 tools/apply_script.py"))
    else:
        if not chapters:
            actions.append((90, "No timestamped chapter lines found — generate estimated chapters from script sections", "python3 tools/chapters_generator.py"))
        else:
            times = [_stamp_to_seconds(c[0]) for c in chapters]
            if times and times[0] != 0:
                actions.append((85, "First chapter is not 0:00 — YouTube requires starting stamp at zero", "python3 tools/chapters_generator.py"))
            gaps = [times[i] - times[i - 1] for i in range(1, len(times))] if len(times) > 1 else []
            if any(g < 10 for g in gaps):
                actions.append((75, "One or more gaps under 10s — YouTube may ignore short gaps; regenerate or adjust", "python3 tools/chapters_generator.py"))
            if len(chapters) < 3:
                actions.append((70, f"Only {len(chapters)} chapters — prefer 3–6 covering structure for better navigation", "python3 tools/chapters_generator.py"))
            if any(not c[1] or len(c[1]) < 3 for c in chapters):
                actions.append((65, "Short or empty chapter titles — regenerate for clearer operational titles", "python3 tools/chapters_generator.py"))

    if has_script or chapters:
        actions.append((50, "Scan chapter titles for weak/generic language or consistency with script", "python3 tools/chapters_scan.py"))
        actions.append((40, "Check consistency between chapters and description/publish text", "python3 tools/chapters_description_consistency.py"))

    if not any(a[0] >= 50 for a in actions):
        actions.append((20, "Technical signals clear; focus on human sensory review of chapter flow and accuracy", "python3 tools/chapters_one_stop_guide.py"))
        actions.append((10, "Confirm human approval of chapters package then proceed to publish path", "python3 tools/chapters_one_stop_guide.py"))

    # Sort by priority descending, take top 5
    actions.sort(key=lambda x: -x[0])
    top = actions[:5]

    print("## TOP PRIORITY ACTIONS (highest leverage first)")
    if not top:
        print("- No major soft flags. Focus on human confirmation of chapter quality and coverage.")
        print(f"  next: python3 tools/chapters_one_stop_guide.py {packet}")
    else:
        for i, (_, desc_text, tool) in enumerate(top, 1):
            print(f"{i}. {desc_text}")
            print(f"   next: {tool} {packet}")
    print()

    print("## RECOMMENDED FULL PATH")
    print(f"- one-stop starter: python3 tools/chapters_one_stop_guide.py {packet}")
    print(f"- generate: python3 tools/chapters_generator.py {packet}")
    print(f"- scan: python3 tools/chapters_scan.py {packet}")
    print(f"- consistency: python3 tools/chapters_description_consistency.py {packet}")
    print()
    print("Soft only. Do not invent chapters or timestamps. Primary remaining human gate remains OAuth secrets while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
