#!/usr/bin/env python3
"""Print a per-beat expansion checklist for draft.md body beats.

Grounded in idea.md mechanism/problem. For each body beat, lists concrete
elements the agent should add when expanding the short starting WORDS from
draft_md_starter.py to the 140–220 spoken-word target: worked example of the
mechanism on the packet stall, a distinction, an operational test the viewer
can run the same day, and a failure-mode scene when the mechanism is absent.
Does not invent spoken lines, statistics, anecdotes, or claims.
Does not write files. Complements draft_md_starter.py and expand_starter.py
by turning the expansion step into a structured checklist instead of free-form
writing, reducing padding and slop risk for every future packet.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from phrase_utils import shorten as _shorten
from idea_utils import extract
from expansion_checklists import checklist_for

def recommended_actions(packet: str) -> list[str]:
    """Provide concrete copy-paste next steps after the per-beat expansion checklist."""
    p = packet
    return [
        f"skeleton: python3 tools/draft_md_starter.py {p}  # ready-to-copy draft.md with starting WORDS",
        f"expand: paste skeleton, then expand each beat using the checklist items above to 140-220 words",
        f"coach: python3 tools/draft_expansion_coach.py {p} or python3 tools/draft_short_beat_coach.py {p} for progress + targeted guidance",
        f"quality: python3 tools/draft_pre_apply_coach.py {p} for full signals before apply",
        f"apply: python3 tools/apply_script.py {p} --from {p}/draft.md --write --refresh once signals clear",
    ]

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Print per-beat expansion checklist for draft.md. No invented spoken lines."
    )
    parser.add_argument("packet", help="Packet folder containing idea.md")
    args = parser.parse_args()
    path = Path(args.packet).resolve()
    idea = path / "idea.md"
    if not idea.is_file():
        print(f"No idea.md in {args.packet}", file=sys.stderr)
        return 1

    text = idea.read_text(encoding="utf-8")
    mech, problem, _ = extract(text)
    mech = mech or "the written default"
    problem = problem or "the stall"
    base = _shorten(mech, 50)

    print("DRAFT BEAT EXPANSION STARTER (checklist only; expand starting WORDS to 140–220; no invented lines/stats)")
    print(f"Packet: {path.name}")
    print(f"Mechanism: {mech}")
    print(f"Problem/stall: {problem}")
    print()
    print("For each body beat in draft.md (from draft_md_starter.py), add the following concrete elements")
    print("while expanding to the word target. Prefer observable scenes, decisions, and procedures over slogans.")
    print()
    beats = [
        ("Beat 1 — Install the default", checklist_for("Beat 1 — Install the default", mech)),
        ("Beat 2 — Place the cue", checklist_for("Beat 2 — Place the cue", mech)),
        ("Beat 3 — One small test", checklist_for("Beat 3 — One small test", mech)),
        ("Beat 4 — Failure mode", checklist_for("Beat 4 — Failure mode", mech)),
        ("Beat 5 — Keep the constraint", checklist_for("Beat 5 — Keep the constraint", mech)),
    ]
    for title, items in beats:
        print(f"## {title}")
        for item in items:
            print(f"- {item}")
        print("<!-- Expand the starting WORDS to 140–220 spoken words using only the above elements. -->")
        print()
    print("---")
    print("## RECOMMENDED NEXT (copy-paste ready; no invent)")
    for rec in recommended_actions(str(path)):
        print(f"- {rec}")
    print()
    print("Next (do not invent sources, numbers, or anecdotes):")
    print("1. Copy the draft.md skeleton from tools/draft_md_starter.py into the packet.")
    print("2. For each body beat, expand using the checklist items above.")
    print("3. Run tools/draft_expansion_coach.py or tools/draft_short_beat_coach.py for progress.")
    print("4. Run tools/draft_pre_apply_coach.py before apply_script --write.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
