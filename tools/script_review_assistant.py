#!/usr/bin/env python3
"""Soft script review assistant for focused human review on the high-labor script stage.

Aggregates soft signals from spoken WORDS: total band, hook length, beat count,
unsourced claims (digits/hedges), anti-slop phrases, and cadence/repetition hints.
Surfaces a prioritized list of review items so a human can focus the read-aloud
and edit pass instead of running four separate tools.

Soft only: no invented content or media; no writes; no generation; no API.
Reduces sequential inspection + decision labor on script review (compounding for
every future packet). Complements words.py, claim_scan.py, quality_scan.py,
and cadence_repetition_scan.py.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from phrase_utils import (
    ANTI_SLOP_PATTERNS,
    HEDGE_PATTERNS,
    compile_word_boundary_patterns,
    spoken_words,
    count_spoken_words,
    context_snippet,
)

# Soft bands from production rules (explainer-6-10min)
WORD_BAND = (900, 1500)
HOOK_BAND = (20, 35)

_HEDGE_RES = compile_word_boundary_patterns(HEDGE_PATTERNS)
_SLOP_RES = compile_word_boundary_patterns(ANTI_SLOP_PATTERNS)


def find_hits(body: str, patterns, res) -> list[tuple[str, str]]:
    hits = []
    for phrase, cre in zip(patterns, res):
        m = cre.search(body)
        if m:
            ctx = context_snippet(body, m)
            hits.append((phrase, ctx))
    return hits


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft aggregated review signals for script (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    source = packet / "script.md"
    if not source.is_file():
        source = packet / "draft.md"
    if not source.is_file():
        print("No script.md or draft.md found.")
        print("Next: python3 tools/script_one_stop_guide.py", packet)
        return 0

    text = source.read_text(encoding="utf-8", errors="replace")
    body = spoken_words(text)
    n_words = count_spoken_words(body)

    print("SCRIPT REVIEW ASSISTANT (soft; focused review signals only)")
    print(f"Packet: {packet}")
    print(f"Source: {source.name}")
    print("Aggregates band, structure, claims, quality, cadence. No invented content.")
    print("=" * 76)
    print()

    # Word band
    lo, hi = WORD_BAND
    if n_words < lo:
        band_status = f"BELOW ({n_words} < {lo}; add ~{lo - n_words})"
    elif n_words > hi:
        band_status = f"ABOVE ({n_words} > {hi}; cut ~{n_words - hi})"
    else:
        band_status = f"IN BAND ({n_words} in {lo}-{hi})"
    print(f"## WORD BAND")
    print(f"- Spoken words: {n_words}")
    print(f"- Status: {band_status}")
    print()

    # Structure: hook + beats
    sections = re.findall(r"^##\s+(.+)$", text, re.M)
    hook_words = 0
    for sec in sections:
        if sec.lower().startswith("hook"):
            # rough extract
            hook_m = re.search(rf"##\s+{re.escape(sec)}\s*\n(.*?)(?=\n## |\Z)", text, re.S)
            if hook_m:
                hook_body = spoken_words(hook_m.group(1))
                hook_words = count_spoken_words(hook_body)
            break
    beat_count = sum(1 for s in sections if s.lower().startswith("beat"))
    print(f"## STRUCTURE")
    print(f"- Hook words: {hook_words} (target {HOOK_BAND[0]}-{HOOK_BAND[1]})")
    print(f"- Beat headings: {beat_count} (typical 4-7)")
    print()

    # Claims (simple digit + hedge; research presence soft)
    research_ok = (packet / "research.md").is_file() or (packet / "sources.md").is_file()
    digits = re.findall(r"\b\d+\b", body)
    hedges = find_hits(body, HEDGE_PATTERNS, _HEDGE_RES)
    claim_notes = []
    if digits and not research_ok:
        claim_notes.append(f"digits present ({len(digits)} tokens) but no research.md/sources.md")
    elif digits:
        claim_notes.append(f"digits present ({len(set(digits))} unique); confirm sources cite them")
    if hedges:
        claim_notes.append(f"{len(hedges)} hedge phrases (e.g. {hedges[0][0]})")
    print(f"## CLAIMS (soft)")
    if claim_notes:
        for note in claim_notes:
            print(f"- {note}")
    else:
        print("- No obvious unsourced digits or hedges detected in WORDS.")
    print()

    # Quality / anti-slop
    slop_hits = find_hits(body, ANTI_SLOP_PATTERNS, _SLOP_RES)
    print(f"## QUALITY / ANTI-SLOP")
    if slop_hits:
        print(f"- {len(slop_hits)} anti-slop phrases (review first):")
        for phrase, ctx in slop_hits[:5]:
            print(f"  - {phrase} [{ctx}]")
    else:
        print("- No anti-slop patterns matched.")
    print()

    # Cadence hint (simple)
    sents = [s.strip() for s in re.findall(r"[^.!?]+[.!?]+", body) if s.strip()]
    cadence_notes = []
    if len(sents) >= 5:
        lengths = [len(re.findall(r"\b\w+\b", s)) for s in sents]
        mean = sum(lengths) / len(lengths)
        long_pct = 100 * sum(1 for L in lengths if L > 25) / len(lengths)
        if long_pct > 25:
            cadence_notes.append(f"~{long_pct:.0f}% long sentences (>25 words); possible dense delivery")
        if mean > 22:
            cadence_notes.append(f"mean sentence ~{mean:.1f} words; consider varying length")
    print(f"## CADENCE HINT")
    if cadence_notes:
        for note in cadence_notes:
            print(f"- {note}")
    else:
        print("- No strong cadence flags from simple length check.")
    print()

    # Prioritized next
    print("## PRIORITIZED REVIEW")
    priorities = []
    if n_words < lo or n_words > hi:
        priorities.append("1. Fix word band (words.py for delta/grow/cut)")
    if hook_words and not (HOOK_BAND[0] <= hook_words <= HOOK_BAND[1]):
        priorities.append("2. Adjust hook length to 20-35 words")
    if claim_notes:
        priorities.append("3. Ground or remove claims (claim_scan.py)")
    if slop_hits:
        priorities.append("4. Remove or rewrite anti-slop phrases (quality_scan.py)")
    if cadence_notes:
        priorities.append("5. Read-aloud for cadence (cadence_repetition_scan.py)")
    if not priorities:
        priorities.append("All basic soft signals clear. Run full words.py + claim_scan.py for confirmation.")
    for p in priorities:
        print(f"- {p}")
    print()
    print("## NOTES")
    print("- Soft signals only. Human still owns the final read-aloud and judgment.")
    print("- Primary remaining human gate: python3 tools/oauth_complete_guide.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
