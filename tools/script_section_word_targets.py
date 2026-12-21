#!/usr/bin/env python3
"""Soft section word-target estimator for explainer scripts.

Prints suggested spoken-word ranges per section grounded in docs/format.md
(total target ~1200 words, band 900–1500 at ~150 wpm for 6–10 min).
Reduces recurring “how much should this section be?” decisions when expanding
a draft skeleton. Soft only; no invented content, no writes, no secrets.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


# Grounded in docs/format.md: Hook 20–35 words; total target ~1200 (band 900–1500).
# Remaining body distributed across typical sections with operational bias.
TARGETS = {
    "Hook": (20, 35),
    "Problem": (140, 220),
    "Mechanism": (250, 380),
    "Evidence / Example": (280, 420),
    "Failure / edge": (140, 220),
    "Payoff": (90, 160),
    "Close": (40, 90),
}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft per-section word targets for explainer draft (no writes)"
    )
    parser.add_argument("packet", type=Path, nargs="?", help="Optional packet path (for context only)")
    args = parser.parse_args()

    print("SCRIPT SECTION WORD TARGETS (soft; grounded in docs/format.md)")
    print("Total target ~1200 spoken words (band 900–1500 for 6–10 min at ~150 wpm).")
    if args.packet:
        print(f"Packet (context only): {args.packet.resolve()}")
    print("Use as guidance when expanding a skeleton; do not pad to hit numbers.")
    print("=" * 76)
    print()

    total_lo = sum(lo for lo, hi in TARGETS.values())
    total_hi = sum(hi for lo, hi in TARGETS.values())
    print(f"Suggested ranges (sum of midpoints ≈ 1200):")
    print()
    for section, (lo, hi) in TARGETS.items():
        mid = (lo + hi) // 2
        print(f"## {section}")
        print(f"Target: {lo}–{hi} words (mid ~{mid})")
        print()

    print(f"Sum of lows: {total_lo} | Sum of highs: {total_hi} | Midpoint sum: {(total_lo + total_hi) // 2}")
    print()
    print("## NOTES")
    print("- Hook is hard-constrained (8–12 s / 20–35 words) per docs/format.md.")
    print("- Prefer concrete examples and mechanism detail over padding.")
    print("- After drafting, run: python3 tools/words.py PACKET")
    print("- Complements script_draft_skeleton_from_claims.py and script_claim_expander.py.")
    print()
    print("Do not invent facts to fill ranges. Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
