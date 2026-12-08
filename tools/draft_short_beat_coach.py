#!/usr/bin/env python3
"""Coach expansion of SHORT body beats in draft.md.

Parses draft.md (or script.md), counts spoken words per ## section against
targets, and for every SHORT body beat prints the matching checklist items
from the packet mechanism plus the exact word deficit. Does not invent spoken
lines, statistics, or anecdotes. Complements draft_word_progress.py and
draft_beat_expansion_starter.py by turning the progress table into actionable
per-beat guidance only for the beats that still need work, further reducing
free-form padding for every future packet.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from idea_utils import extract
from expansion_checklists import checklist_for
from word_bands import TARGETS, classify

WORD_RE = re.compile(r"WORDS:\s*(.*?)(?:\nVISUAL:|\n## |\Z)", re.S | re.I)
SECTION_RE = re.compile(r"^##\s+(.+?)$", re.M)


def count_words(text: str) -> int:
    cleaned = re.sub(r"[^\w\s'-]", " ", text)
    return len([w for w in cleaned.split() if w.strip()])


def extract_mech(idea_text: str) -> tuple[str, str]:
    mech, problem, _ = extract(idea_text)
    return mech or "the written default", problem or "the stall"



def recommended_actions(short_count: int, packet_path: Path) -> list[str]:
    """Map SHORT-beat signals to smallest useful next tool with concrete copy-paste commands (no invent)."""
    p = str(packet_path)
    recs = []
    if short_count > 0:
        recs.append(f"expand: grow the SHORT beats using the checklists above; then re-run python3 tools/draft_short_beat_coach.py {p} or python3 tools/draft_expansion_coach.py {p}")
    else:
        recs.append(f"no SHORT beats: proceed to full progress view with python3 tools/draft_expansion_coach.py {p} or quality gate python3 tools/draft_pre_apply_coach.py {p}")
    recs.append(f"quality gate: after expansion, run python3 tools/draft_pre_apply_coach.py {p} for all signals + copy-paste next")
    return recs


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Coach SHORT body beats in draft.md. No invented spoken lines."
    )
    parser.add_argument("packet", help="Packet folder containing draft.md and idea.md")
    args = parser.parse_args()
    path = Path(args.packet).resolve()
    draft = path / "draft.md"
    source = draft if draft.is_file() else path / "script.md"
    idea = path / "idea.md"
    if not source.is_file():
        print(f"No draft.md or script.md in {args.packet}", file=sys.stderr)
        return 1
    if not idea.is_file():
        print(f"No idea.md in {args.packet}", file=sys.stderr)
        return 1

    text = source.read_text(encoding="utf-8").replace("\r\n", "\n")
    idea_text = idea.read_text(encoding="utf-8")
    mech, problem = extract_mech(idea_text)
    sections = SECTION_RE.findall(text)
    words_blocks = WORD_RE.findall(text)

    print("DRAFT SHORT BEAT COACH (targeted guidance for SHORT body beats only; no invented lines/stats)")
    print(f"Source: {source.name}")
    print(f"Packet: {path.name}")
    print(f"Mechanism: {mech}")
    print()

    block_idx = 0
    short_count = 0
    for heading in sections:
        kind = classify(heading)
        count = 0
        if block_idx < len(words_blocks):
            count = count_words(words_blocks[block_idx])
            block_idx += 1
        if kind != "beat":
            continue
        lo, hi = TARGETS["beat"]
        if count >= lo:
            continue
        short_count += 1
        deficit = lo - count
        print(f"## {heading.strip()}  ({count} words, SHORT by {deficit})")
        print("Add these concrete elements while expanding (do not invent sources, numbers, or anecdotes):")
        for item in checklist_for(heading, mech):
            print(f"- {item}")
        print(f"<!-- Grow by ~{deficit} spoken words using only the above. Aim for {lo}-{hi}. -->")
        print()

    if short_count == 0:
        print("No SHORT body beats. Run draft_word_progress.py for the full table.")
    else:
        print(f"---\n{short_count} SHORT body beat(s). Expand using the items above, then re-run this tool.")
    print()

    print("## RECOMMENDED NEXT (signal-specific; copy-paste ready; no invent)")
    for rec in recommended_actions(short_count, path):
        print(f"- {rec}")
    print()

    print("Next (do not invent sources, numbers, or anecdotes):")
    print("- Prefer concrete mechanism language; avoid anti-slop phrases in docs/content_quality.md.")
    print("- Run python3 tools/quality_scan.py and python3 tools/claim_scan.py before apply_script.py --write.")
    print("This tool writes nothing. Preferred unblocked path remains human OAuth for publish.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
