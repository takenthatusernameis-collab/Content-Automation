#!/usr/bin/env python3
"""Print a structured human-friendly quality / originality spot-check list.

Parses existing script.md (and idea.md if present) in a packet.
Prints anti-slop hit counts (top priority), basic originality signals, total spoken words,
and soft flags so a human can scan faster than running separate scanners or reading raw text.
Hard gates remain elsewhere (quality_scan.py, originality_report.py, apply_script).
Does not invent content, rewrite files, or call YouTube.
Reduces recurring script draft/originality review minutes across future videos.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# Prefer shared helpers
try:
    from phrase_utils import ANTI_SLOP_PATTERNS, spoken_words, count_spoken_words, compile_word_boundary_patterns
except ImportError:
    # Minimal fallback
    ANTI_SLOP_PATTERNS = (
        "in today's fast-paced world", "let's dive in", "game changer", "unlock your potential",
        "the key is", "in conclusion", "to summarize",
    )
    def spoken_words(text: str) -> str:
        return text
    def count_spoken_words(text: str) -> int:
        return len(text.split())
    def compile_word_boundary_patterns(phrases):
        return tuple(re.compile(r"\b" + re.escape(p) + r"\b", re.I) for p in phrases)

TARGET_BAND = (900, 1500)

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Print structured quality/originality spot-check list (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}")
        return 1

    script_path = packet / "script.md"
    if not script_path.is_file():
        print(f"No script.md found in {packet}")
        print("Hard gates remain: quality_scan.py, originality_report.py, apply_script.py.")
        return 1

    text = script_path.read_text(encoding="utf-8", errors="replace")
    body = spoken_words(text)
    total_words = count_spoken_words(body)

    print("QUALITY SPOTCHECK ASSISTANT (structured review list; no invent, no write)")
    print(f"Packet: {packet}")
    print("Source: script.md (+ idea.md if present)")
    print("Hard gates remain: quality_scan.py, originality_report.py, apply_script dry-run.")
    print("Do not invent rewrites; flags are soft hints only.")
    print("=" * 70)
    print()

    flags = []

    # Word band
    in_band = TARGET_BAND[0] <= total_words <= TARGET_BAND[1]
    print(f"Total spoken words: {total_words}  {'in band' if in_band else f'OUT OF BAND (target {TARGET_BAND[0]}-{TARGET_BAND[1]})'}")
    if not in_band:
        flags.append("word_count_out_of_band")

    # Anti-slop hits
    pattern_res = compile_word_boundary_patterns(ANTI_SLOP_PATTERNS)
    hits = []
    for phrase, cre in zip(ANTI_SLOP_PATTERNS, pattern_res):
        count = len(list(cre.finditer(body)))
        if count:
            hits.append((phrase, count))
    hits.sort(key=lambda x: -x[1])
    print(f"Anti-slop hits: {len(hits)} distinct phrases ({sum(c for _, c in hits)} total occurrences)")
    for phrase, count in hits[:5]:
        print(f"  - {phrase} x{count}")
    if hits:
        flags.append(f"anti_slop_hits_{len(hits)}")
        if any(c > 1 for _, c in hits):
            flags.append("repeated_anti_slop")

    # Basic originality signals (lightweight)
    idea_path = packet / "idea.md"
    mechanism = ""
    if idea_path.is_file():
        idea_text = idea_path.read_text(encoding="utf-8", errors="replace")
        # Simple extract: look for Mechanism: or similar
        m = re.search(r"[Mm]echanism[:\s]+(.+)", idea_text)
        if m:
            mechanism = m.group(1).strip().split("\n")[0][:80]
    print(f"Mechanism (from idea if present): {mechanism or '(none detected)'}")
    if mechanism and mechanism.lower() not in body.lower():
        flags.append("mechanism_not_echoed_in_script")

    # Concrete markers rough count
    concrete = len(re.findall(r"\b(write|open|start|record|rewrite|pick|send|close)\b", body, re.I))
    print(f"Rough concrete action markers: {concrete}")
    if concrete < 4:
        flags.append("few_concrete_actions")

    print()
    if flags:
        print("Soft flags (human still verifies; do not invent rewrites):")
        for f in flags:
            print(f"  - {f}")
    else:
        print("No soft flags raised.")
    print()
    print("These flags are soft hints only. Run quality_scan.py and originality_report.py for deeper signals.")
    print("Spot-check time is reduced by scanning this list instead of separate tools or raw text.")
    print("Prefer operational claims and specific mechanisms. See docs/content_quality.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
