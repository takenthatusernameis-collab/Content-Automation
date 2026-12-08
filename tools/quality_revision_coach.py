#!/usr/bin/env python3
"""Soft quality revision coach for highest-labor script stages.

Combines anti-slop (quality_scan) and claim hygiene (claim_scan) hits with
mechanism-grounded soft revision suggestions. Prefers draft.md then script.md.
Does not invent spoken lines, rewrite files, or call YouTube. Soft informational only.

Reduces recurring human minutes on Script draft + originality by surfacing
concrete, non-invented revision directions for quality signals in one focused view.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    from quality_scan import hits as quality_hits
    from claim_scan import hits as claim_hits
except ImportError:
    print("Missing quality_scan or claim_scan helpers", file=sys.stderr)
    sys.exit(1)

try:
    from idea_utils import extract as extract_idea
except ImportError:
    def extract_idea(text: str):
        return "", "", ""

from expansion_checklists import _short_mech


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
        description="Soft quality revision coach (anti-slop + claim hits + mechanism-grounded suggestions; no invent)."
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

    mech = "the written default"
    idea_path = packet / "idea.md"
    if idea_path.is_file():
        try:
            m, _p, _t = extract_idea(idea_path.read_text(encoding="utf-8", errors="replace"))
            mech = m or mech
        except Exception:
            pass

    print("QUALITY REVISION COACH (soft anti-slop + claim signals + grounded suggestions)")
    print(f"Packet: {packet}")
    print(f"Source: {source}")
    print(f"Mechanism: {mech[:100]}{'...' if len(mech) > 100 else ''}")
    print("Soft only; no invent, no write. Hits are revision signals.")
    print("=" * 76)
    print()

    q_hits = quality_hits(text)
    if not q_hits:
        print("Anti-slop: clear (no high-precision hits)")
    else:
        print(f"Anti-slop hits: {len(q_hits)} distinct")
        for phrase, count, ctx in q_hits[:5]:
            print(f"  - {phrase} x{count} [{ctx}]")
            print(f"    Suggestion: {suggest_for_slop(phrase, mech)}")
    print()

    # Claim hits need research.md if present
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
    print(f"- full quality brief: python3 tools/quality_prep_brief.py {p}")
    print(f"- individual: python3 tools/quality_scan.py {p}")
    print(f"- claims: python3 tools/claim_scan.py {p}")
    print(f"- pre-apply combined: python3 tools/draft_pre_apply_coach.py {p}")
    print()
    print("Revise spoken WORDS for any remaining signals before apply. Prefer concrete mechanism language.")
    print("Prefer the human OAuth step for publish once local gates pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
