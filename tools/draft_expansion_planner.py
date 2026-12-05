#!/usr/bin/env python3
"""Plan precise spoken-word expansion deltas for draft.md or script.md.

Parses sections, counts spoken words against format bands, and prints a
clear expansion plan: current, target midpoint, delta needed, priority.
Does not invent content, rewrite files, or call YouTube. Soft informational
only. Complements draft_word_progress.py and draft_expansion_coach.py by
giving exact numeric targets so expansion is less free-form and faster.
Reduces recurring human minutes on Script draft + originality and Script
final / expand stages across every future packet.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

WORD_RE = re.compile(r"WORDS:\s*(.*?)(?:\nVISUAL:|\n## |\Z)", re.S | re.I)
SECTION_RE = re.compile(r"^##\s+(.+?)$", re.M)

TARGETS = {
    "hook": (20, 35),
    "payoff": (40, 70),
    "beat": (140, 220),
    "cta": (40, 80),
    "total": (900, 1500),
}


def count_words(text: str) -> int:
    cleaned = re.sub(r"[^\w\s'-]", " ", text or "")
    return len([w for w in cleaned.split() if w.strip()])


def classify(heading: str) -> str:
    h = heading.lower().strip()
    if h.startswith("hook"):
        return "hook"
    if "payoff" in h:
        return "payoff"
    if "cta" in h or "call to action" in h:
        return "cta"
    if "beat" in h:
        return "beat"
    return "other"


def midpoint(band: tuple[int, int]) -> int:
    return (band[0] + band[1]) // 2


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Print precise word-band expansion plan for draft/script (no invent)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    source = packet / "draft.md"
    name = "draft.md"
    if not source.is_file():
        source = packet / "script.md"
        name = "script.md"
    if not source.is_file():
        print(f"No draft.md or script.md in {packet}")
        return 1

    text = source.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
    sections = SECTION_RE.findall(text)
    words_blocks = WORD_RE.findall(text)

    print("DRAFT EXPANSION PLANNER (precise deltas to midpoints; soft only; no invent)")
    print(f"Packet: {packet}")
    print(f"Source: {name}")
    print("Targets from docs/format.md: Hook 20-35, Payoff 40-70, Beats 140-220, CTA 40-80, total 900-1500.")
    print("Deltas are to the midpoint of each band. Human expands with concrete examples, not padding.")
    print("=" * 72)
    print()

    total = 0
    plans = []
    block_idx = 0
    for heading in sections:
        kind = classify(heading)
        spoken = words_blocks[block_idx] if block_idx < len(words_blocks) else ""
        block_idx += 1
        wc = count_words(spoken)
        total += wc
        band = TARGETS.get(kind, TARGETS["beat"])
        mid = midpoint(band)
        delta = mid - wc
        status = "OK" if band[0] <= wc <= band[1] else ("SHORT" if wc < band[0] else "LONG")
        plans.append((heading, kind, wc, mid, delta, status, band))

    print(f"{'Section':<40} {'Words':>6} {'Mid':>5} {'Delta':>6} {'Status':<6}")
    print("-" * 72)
    for heading, kind, wc, mid, delta, status, band in plans:
        short_head = heading[:38]
        print(f"{short_head:<40} {wc:>6} {mid:>5} {delta:>+6} {status:<6}")

    total_mid = midpoint(TARGETS["total"])
    total_delta = total_mid - total
    total_status = "OK" if TARGETS["total"][0] <= total <= TARGETS["total"][1] else "SHORT" if total < TARGETS["total"][0] else "LONG"
    print("-" * 72)
    print(f"{'TOTAL':<40} {total:>6} {total_mid:>5} {total_delta:>+6} {total_status:<6}")
    print()

    shorts = [p for p in plans if p[5] == "SHORT"]
    if shorts:
        print("Priority expansion targets (largest absolute delta first):")
        for heading, kind, wc, mid, delta, status, band in sorted(shorts, key=lambda x: -abs(x[4]))[:5]:
            print(f"  - {heading.strip()}: add ~{max(0, delta)} words (to midpoint {mid}; band {band[0]}-{band[1]})")
        print()
    else:
        print("All sections within bands. Check total and quality scans next.")
        print()

    print("## RECOMMENDED NEXT (copy-paste ready; no invent)")
    p = str(packet)
    if shorts or total_status != "OK":
        print(f"- expand: use the deltas above + python3 tools/draft_expansion_coach.py {p}")
        print(f"- or python3 tools/draft_beat_expansion_starter.py {p} for grounded checklists")
        print(f"- re-check: python3 tools/draft_expansion_planner.py {p} or draft_word_progress.py {p}")
    else:
        print(f"- aligned: python3 tools/draft_pre_apply_coach.py {p} then quality_scan.py / claim_scan.py")
        print(f"- then python3 tools/apply_script.py {p} --from {p}/draft.md --write --refresh if clear")
    print(f"- focused review: python3 tools/script_focus_spotcheck.py {p}")
    print()
    print("These are soft targets only. Add concrete actions, examples, distinctions, or failure modes.")
    print("Do not invent statistics, anecdotes, or pad with slogans. Hard gates remain elsewhere.")
    print("Prefer the human OAuth step for publish once local gates pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
