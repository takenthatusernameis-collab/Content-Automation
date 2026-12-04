#!/usr/bin/env python3
"""Advise on highest-impact actions for top recurring labor stages.

Focuses on Script draft + originality and Script final / expand (top recurring after OAuth).
If a packet is given, runs lightweight checks (via existing helpers or direct parse)
and surfaces concrete soft flags that a human or agent can address to reduce review minutes.
Soft informational only. Does not invent content, rewrite files, or call YouTube.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

try:
    from phrase_utils import extract_sections, count_spoken_words, spoken_words
except ImportError:
    print("phrase_utils not available; falling back to basic parse", file=sys.stderr)
    extract_sections = None  # type: ignore

TARGET_TOTAL = (900, 1500)
HOOK_BAND = (20, 35)
SHORT_SECTION = 30
LONG_SECTION = 250


def analyze_script(packet: Path) -> list[str]:
    """Return soft-flag suggestions for script stages."""
    suggestions: list[str] = []
    script = packet / "script.md"
    if not script.is_file():
        suggestions.append("No script.md found. Run apply_script.py (dry-run) then write, or use draft starters.")
        return suggestions

    text = script.read_text(encoding="utf-8", errors="replace")
    if extract_sections is None:
        suggestions.append("Could not parse sections; check script.md manually or ensure phrase_utils is importable.")
        return suggestions

    sections = extract_sections(text)
    if not sections:
        suggestions.append("SCRIPT_UNPARSEABLE: no ## sections. Check format against production rules.")
        return suggestions

    total = 0
    hook_ok = False
    short_count = 0
    long_count = 0
    for sec in sections:
        wc = count_spoken_words(sec.get("spoken", ""))
        total += wc
        title = sec.get("title", "").lower()
        if title.startswith("hook"):
            if HOOK_BAND[0] <= wc <= HOOK_BAND[1]:
                hook_ok = True
            else:
                suggestions.append(f"Hook section '{sec['title']}' is {wc} words (target {HOOK_BAND[0]}-{HOOK_BAND[1]}). Tighten or expand for better retention.")
        if wc < SHORT_SECTION and not title.startswith("hook"):
            short_count += 1
        if wc > LONG_SECTION:
            long_count += 1

    if not (TARGET_TOTAL[0] <= total <= TARGET_TOTAL[1]):
        suggestions.append(f"Total spoken words {total} outside target {TARGET_TOTAL[0]}-{TARGET_TOTAL[1]}. Adjust section lengths or use script_expander.")
    if short_count > 2:
        suggestions.append(f"{short_count} sections are very short (<{SHORT_SECTION} words). Expand key ideas for better pacing.")
    if long_count > 1:
        suggestions.append(f"{long_count} sections are long (>{LONG_SECTION} words). Split or tighten for readability/cadence.")
    if not hook_ok and any(s.get("title", "").lower().startswith("hook") for s in sections):
        pass  # already flagged
    elif not any(s.get("title", "").lower().startswith("hook") for s in sections):
        suggestions.append("No clear Hook section detected. Add or label one for stronger open.")

    # Simple repetition hint (lightweight; full scan is cadence_repetition_scan.py)
    words = spoken_words(text).lower().split()
    if len(words) > 50:
        from collections import Counter
        bi = [" ".join(words[i:i+2]) for i in range(len(words)-1)]
        counts = Counter(bi)
        repeats = [p for p, c in counts.items() if c >= 4 and len(p) > 5]
        if repeats:
            suggestions.append(f"Possible repeated bigrams (e.g. '{repeats[0]}'). Run tools/cadence_repetition_scan.py for full signals.")

    if not suggestions:
        suggestions.append("Script looks within soft bands. Run quality_spotcheck_assistant.py and script_expand_spotcheck_assistant.py for deeper review.")
    return suggestions


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Advise on top recurring labor stages (script-focused). Soft only."
    )
    parser.add_argument("packet", nargs="?", type=Path, help="Optional packet folder to analyze")
    args = parser.parse_args()

    print("TOP LABOR ACTION ADVISOR (script stages; soft flags only; no invent, no write)")
    print("Primary remaining gate is still the human OAuth step (one-time, ~10-20 min).")
    print("Prefer reductions in Script draft / final that compound across many videos.")
    print()
    print("Top recurring stages (from labor map, OAuth excluded):")
    print("  1. Narration (future human 15-40 min) -> vo_spotcheck_assistant.py (Q1 uses generated)")
    print("  2. Script draft + originality (6-18 min) -> script_spotcheck_assistant.py + quality_scan.py")
    print("  3. Script final / expand (4-12 min) -> script_expand_spotcheck_assistant.py")
    print()

    if args.packet:
        packet = args.packet.resolve()
        if not packet.is_dir():
            print(f"Not a directory: {packet}")
            return 1
        print(f"Analyzing packet: {packet}")
        print("-" * 60)
        flags = analyze_script(packet)
        for i, s in enumerate(flags, 1):
            print(f"{i}. {s}")
        print()
        print("Suggested next commands (soft review):")
        print(f"  python3 tools/script_spotcheck_assistant.py {packet}")
        print(f"  python3 tools/script_expand_spotcheck_assistant.py {packet}")
        print(f"  python3 tools/cadence_repetition_scan.py {packet}")
        print(f"  python3 tools/quality_spotcheck_assistant.py {packet}")
    else:
        print("No packet given. Provide one to get packet-specific soft flags.")
        print("Example: python3 tools/top_labor_action_advisor.py videos/001-example")

    print()
    print("These suggestions reduce review minutes; human still verifies. Hard gates remain elsewhere.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
