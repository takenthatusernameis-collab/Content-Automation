#!/usr/bin/env python3
"""Print the single highest-leverage next soft tool for script stages.

Analyzes draft.md or script.md for short-section deltas, structure gaps,
anti-slop hits, and cadence signals, then recommends exactly one copy-paste
command (full review coach, quality coach, expansion planner, or structure
focus). Does not invent content, rewrite files, or call YouTube.
Soft informational only.

Reduces recurring human minutes on Script draft + originality and Script
final / expand by eliminating "which tool next" decision time. Compounds
across every future packet. Complements script_full_review_coach.py and
script_labor_action_plan.py.
"""

from __future__ import annotations

import argparse
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

try:
    from phrase_utils import (
        extract_sections,
        count_spoken_words,
        spoken_words,
        ANTI_SLOP_PATTERNS,
        compile_word_boundary_patterns,
    )
except ImportError:
    def normalize(text: str) -> str:
        return text.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')

    def extract_sections(text: str) -> list[dict[str, str]]:
        sections: list[dict[str, str]] = []
        parts = re.split(r"^##[ \t]+", text.replace("\r\n", "\n"), flags=re.M)
        for part in parts[1:]:
            lines = part.splitlines()
            if not lines:
                continue
            title = lines[0].strip()
            body = "\n".join(lines[1:])
            words_m = re.search(r"^WORDS:\s*\n(.*?)(?=^VISUAL:|^##|\Z)", body, re.M | re.S)
            spoken = (words_m.group(1).strip() if words_m else body)
            spoken = re.sub(r"\s+", " ", spoken).strip()
            sections.append({"title": title, "spoken": normalize(spoken)})
        return sections

    def count_spoken_words(text: str) -> int:
        cleaned = re.sub(r"[^\w\s'-]", " ", normalize(text or ""))
        return len([w for w in cleaned.split() if w.strip()])

    def spoken_words(text: str) -> str:
        return text

    ANTI_SLOP_PATTERNS = (
        "in today's fast-paced world", "let's dive in", "game changer", "unlock your potential",
        "the key is", "in conclusion", "to summarize",
    )

    def compile_word_boundary_patterns(phrases):
        return tuple(re.compile(r"\b" + re.escape(p) + r"\b", re.I) for p in phrases)

from word_bands import TARGETS, classify, midpoint

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Single recommended next soft tool for highest-labor script stages (no invent)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    path = packet / "draft.md"
    source = "draft.md"
    if not path.is_file():
        path = packet / "script.md"
        source = "script.md"
    if not path.is_file():
        print(f"No draft.md or script.md in {packet}")
        print(f"Recommended: python3 tools/draft_md_starter.py {packet}")
        return 0

    text = path.read_text(encoding="utf-8", errors="replace")
    sections = extract_sections(text)
    if not sections:
        print("SCRIPT_UNPARSEABLE (no ## sections)")
        print(f"Recommended: python3 tools/draft_skeleton_writer.py {packet}")
        return 0

    total = 0
    short_count = 0
    kinds = []
    for sec in sections:
        kind = classify(sec["title"])
        kinds.append(kind)
        wc = count_spoken_words(sec.get("spoken", ""))
        total += wc
        band = TARGETS.get(kind, TARGETS["beat"])
        if wc < band[0]:
            short_count += 1

    total_mid = midpoint(TARGETS["total"])
    total_status = "OK" if TARGETS["total"][0] <= total <= TARGETS["total"][1] else ("SHORT" if total < TARGETS["total"][0] else "LONG")
    has_structure = (
        "hook" in kinds and "payoff" in kinds and "cta" in kinds and 4 <= kinds.count("beat") <= 7
    )

    body = spoken_words(text)
    pattern_res = compile_word_boundary_patterns(ANTI_SLOP_PATTERNS)
    hits = sum(1 for cre in pattern_res if cre.search(body))

    sents = [s.strip() for s in re.findall(r"[^.!?]+[.!?]+", body) if s.strip()]
    cadence_issue = False
    if len(sents) >= 5:
        lengths = [len(re.findall(r"\b[\w'-]+\b", s)) for s in sents]
        try:
            if len(lengths) > 1 and statistics.stdev(lengths) < 4.0 and len(sents) > 8:
                cadence_issue = True
        except statistics.StatisticsError:
            pass
        tokens = re.findall(r"\b[\w'-]+\b", body.lower())
        if len(tokens) > 40:
            bi = [" ".join(tokens[i:i+2]) for i in range(len(tokens)-1)]
            if any(c >= 3 and len(p) > 4 for p, c in Counter(bi).items()):
                cadence_issue = True

    p = str(packet)
    print("SCRIPT STAGE NEXT (single recommended soft tool; highest-labor stages)")
    print(f"Packet: {packet}")
    print(f"Source: {source}")
    print(f"Signals: short_sections={short_count}  total={total_status}  structure={'ok' if has_structure else 'gap'}  anti_slop_hits={hits}  cadence={'issue' if cadence_issue else 'ok'}")
    print()

    if short_count > 0 or total_status != "OK" or hits > 0 or not has_structure:
        rec = f"python3 tools/script_full_review_coach.py {p}"
        reason = "multiple signals (expansion, quality, or structure) — consolidated coach covers them in one view"
    elif hits > 0 or cadence_issue:
        rec = f"python3 tools/quality_revision_coach.py {p}"
        reason = "quality signals present; focused revision coach"
    elif short_count > 0:
        rec = f"python3 tools/draft_expansion_planner.py {p}"
        reason = "short deltas only; detailed planner"
    else:
        rec = f"python3 tools/draft_pre_apply_coach.py {p}"
        reason = "bands and signals clear; pre-apply check before writing script.md"

    print("## RECOMMENDED NEXT (copy-paste)")
    print(rec)
    print(f"Reason: {reason}")
    print()
    print("Soft only; no invent, no write. Prefer concrete mechanism language.")
    print("Prefer the human OAuth step for publish once local gates pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
