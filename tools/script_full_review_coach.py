#!/usr/bin/env python3
"""Consolidated soft full-review coach for highest-labor script stages.

Combines spoken-word status vs bands, prioritized short-section deltas with
mechanism-grounded checklists, anti-slop hits with revision suggestions, and
claim hygiene signals into one focused view. Prefers draft.md then script.md.
Does not invent spoken lines, rewrite files, or call YouTube. Soft informational only.

Reduces recurring human minutes on Script draft + originality and Script final
/ expand by collapsing expansion workspace + quality revision coach into one
copy-paste-friendly output that compounds across every future packet.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    from phrase_utils import extract_sections, count_spoken_words, spoken_words
    from quality_scan import hits as quality_hits
    from claim_scan import hits as claim_hits
except ImportError:
    print("Missing shared helpers (phrase_utils / quality_scan / claim_scan)", file=sys.stderr)
    sys.exit(1)

from word_bands import TARGETS, classify, midpoint
from expansion_checklists import checklist_for, _short_mech

try:
    from idea_utils import extract as extract_idea
except ImportError:
    def extract_idea(text: str):
        return "", "", ""


def suggest_for_slop(phrase: str, mech: str) -> str:
    """Soft non-invented revision direction for a common anti-slop phrase."""
    base = _short_mech(mech)
    low = phrase.lower()
    if "dive" in low or "deep dive" in low:
        return f"Name the concrete {base} instead of announcing a deep dive."
    if "game changer" in low or "unlock" in low or "potential" in low:
        return f"Replace with the operational effect of installing the {base} (what changes the next morning)."
    if "key is" in low or "secret" in low:
        return f"State the exact written default or cue from the {base} that ends the stall."
    if "conclusion" in low or "summarize" in low or "in today's" in low:
        return f"Drop the frame. Open with the stall scene and the {base} that stops the reopen."
    return f"Cut the filler. Use a concrete scene or distinction grounded in the {base}."


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Consolidated soft full-review coach (expansion deltas + checklists + quality signals; no invent)."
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
        return 1

    text = path.read_text(encoding="utf-8", errors="replace")
    sections = extract_sections(text)
    if not sections:
        print("SCRIPT_UNPARSEABLE (no ## sections)")
        return 1

    mech = "the written default"
    idea_path = packet / "idea.md"
    if idea_path.is_file():
        try:
            m, _p, _t = extract_idea(idea_path.read_text(encoding="utf-8", errors="replace"))
            mech = m or mech
        except Exception:
            pass

    print("SCRIPT FULL REVIEW COACH (soft expansion + quality signals in one view)")
    print(f"Packet: {packet}")
    print(f"Source: {source}")
    print(f"Mechanism: {mech[:100]}{'...' if len(mech) > 100 else ''}")
    print("Targets from docs/format.md via word_bands.py: Hook 20-35, Payoff 40-70, Beats 140-220, CTA 40-80, total 900-1500.")
    print("Soft only; no invent, no write. Prefer concrete mechanism language.")
    print("=" * 76)
    print()

    total = 0
    plans = []
    kinds = []
    for sec in sections:
        kind = classify(sec["title"])
        kinds.append(kind)
        wc = count_spoken_words(sec.get("spoken", ""))
        total += wc
        band = TARGETS.get(kind, TARGETS["beat"])
        mid = midpoint(band)
        delta = mid - wc
        status = "OK" if band[0] <= wc <= band[1] else ("SHORT" if wc < band[0] else "LONG")
        plans.append((sec["title"], kind, wc, mid, delta, status, band))

    print(f"{'Section':<42} {'Words':>6} {'Mid':>5} {'Delta':>6} {'Status':<6}")
    print("-" * 76)
    for heading, kind, wc, mid, delta, status, band in plans:
        print(f"{heading[:40]:<42} {wc:>6} {mid:>5} {delta:>+6} {status:<6}")

    total_mid = midpoint(TARGETS["total"])
    total_delta = total_mid - total
    total_status = "OK" if TARGETS["total"][0] <= total <= TARGETS["total"][1] else ("SHORT" if total < TARGETS["total"][0] else "LONG")
    print("-" * 76)
    print(f"{'TOTAL':<42} {total:>6} {total_mid:>5} {total_delta:>+6} {total_status:<6}")
    print()

    has_hook = "hook" in kinds
    has_payoff = "payoff" in kinds
    has_cta = "cta" in kinds
    beat_count = kinds.count("beat")
    print(f"Structure: Hook={'yes' if has_hook else 'NO'}  Payoff={'yes' if has_payoff else 'NO'}  "
          f"CTA={'yes' if has_cta else 'NO'}  Beats={beat_count} (target 4-7)")
    print()

    print("## EXPANSION (largest short deltas first; mechanism-grounded)")
    shorts = [p for p in plans if p[5] == "SHORT"]
    if shorts or total_status != "OK":
        for heading, kind, wc, mid, delta, status, band in sorted(shorts, key=lambda x: -abs(x[4]))[:6]:
            print(f"- Expand '{heading.strip()}': add ~{max(0, delta)} words (to midpoint {mid}; band {band[0]}-{band[1]})")
            if status == "SHORT":
                print("  Suggested elements (no invented lines):")
                for item in checklist_for(heading, mech):
                    print(f"    * {item}")
        if total_status != "OK":
            print(f"- Overall total: add ~{max(0, total_delta)} words to reach midpoint {total_mid}")
    else:
        print("- Sections and total within bands. Focus on quality signals below.")
    print()

    print("## QUALITY SIGNALS (anti-slop + claims)")
    q_hits = quality_hits(text)
    if not q_hits:
        print("Anti-slop: clear (no high-precision hits)")
    else:
        print(f"Anti-slop hits: {len(q_hits)} distinct")
        for phrase, count, ctx in q_hits[:5]:
            print(f"  - {phrase} x{count} [{ctx}]")
            print(f"    Suggestion: {suggest_for_slop(phrase, mech)}")
    print()

    research_path = packet / "research.md"
    research = research_path.read_text(encoding="utf-8", errors="replace") if research_path.is_file() else ""
    c_hits = claim_hits(text, research)
    if not c_hits:
        print("Claim hygiene: clear (no unsourced digits or hedges)")
    else:
        print(f"Claim hits: {len(c_hits)}")
        for kind, token, ctx in c_hits[:4]:
            print(f"  - {kind}:{token} [{ctx}]")
            print("    Suggestion: either cite a real source in research.md / sources.md or rewrite qualitatively without the number/hedge.")
    print()

    print("## RECOMMENDED NEXT (copy-paste ready)")
    p = str(packet)
    print(f"- detailed deltas only: python3 tools/draft_expansion_planner.py {p}")
    print(f"- quality only: python3 tools/quality_revision_coach.py {p}")
    print(f"- labor plan: python3 tools/script_labor_action_plan.py {p}")
    print(f"- pre-apply: python3 tools/draft_pre_apply_coach.py {p}")
    print()
    print("Revise spoken WORDS for any remaining signals before apply. Prefer concrete mechanism language.")
    print("Prefer the human OAuth step for publish once local gates pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
