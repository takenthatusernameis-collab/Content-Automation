#!/usr/bin/env python3
"""One-stop soft guide for starting and completing an idea / topic.

Extracts existing idea fields (if any), prints a copy-paste idea.md starter
with guiding questions per field, soft channel-alignment hints, and
concrete-system notes. Soft only; no invented content, no writes, no API,
no secrets.

Reduces sequential tool runs and decision labor on the idea stage (2–5 min)
that feeds research and the highest-labor script stage by delivering a
complete starting package in one command. Complements idea_full_check.py
and idea_labor_action_plan.py.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

FIELDS = (
    "topic",
    "viewer",
    "problem",
    "mechanism (the system, not the pep talk)",
    "why now",
    "related videos to avoid repeating",
)

STALL_WORDS = ("stall", "start", "friction", "decide", "morning", "list", "avoid")
SYSTEM_WORDS = ("system", "default", "install", "cue", "constraint", "written", "process", "checklist")


def extract_field(text: str, field: str) -> str:
    if not text:
        return ""
    needle = f"- {field}:"
    for line in text.splitlines():
        if line.startswith(needle):
            return line.split(":", 1)[1].strip()[:160]
    m = re.search(rf"^{re.escape(field)}\s*[:|-]\s*(.+)$", text, re.MULTILINE | re.IGNORECASE)
    if m:
        return m.group(1).strip()[:160]
    return ""


def field_questions(field: str) -> list[str]:
    qs = {
        "topic": [
            "What specific stall or friction does this topic name for the viewer?",
            "Is the topic operational (a system/default) rather than motivational?",
        ],
        "viewer": [
            "Who already plans but stalls when it is time to start?",
            "What concrete situation shows the stall without inventing a persona?",
        ],
        "problem": [
            "What concrete cost or delay does the stall produce?",
            "Which observable friction can be named without general slogans?",
        ],
        "mechanism (the system, not the pep talk)": [
            "What small default, cue, constraint, or checklist can be installed the same day?",
            "Where does the system live (written, location, trigger) so it is operational?",
        ],
        "why now": [
            "What recent or recurring condition makes this stall timely?",
            "Is the timing grounded in the mechanism rather than urgency language?",
        ],
        "related videos to avoid repeating": [
            "Which existing videos already cover a similar stall or system?",
            "What unique angle does this idea keep so it does not repeat?",
        ],
    }
    return qs.get(field, ["Fill only with a concrete, operational description."])


def main() -> int:
    parser = argparse.ArgumentParser(
        description="One-stop soft guide for idea/topic start and fill (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("IDEA ONE-STOP GUIDE (soft; copy-paste ready; no invented content)")
    print(f"Packet: {packet}")
    print("Combines existing fields + starter skeleton + guiding questions + soft alignment hints.")
    print("Reduces sequential runs on the idea stage that feeds research and script.")
    print("=" * 76)
    print()

    idea = packet / "idea.md"
    extracted: dict[str, str] = {}
    if idea.is_file():
        text = idea.read_text(encoding="utf-8", errors="replace")
        for field in FIELDS:
            short = field.split("(")[0].strip()
            extracted[short] = extract_field(text, field)

    print("## EXTRACTED CONTEXT")
    for short in ("topic", "viewer", "problem", "mechanism", "why now", "related videos to avoid repeating"):
        val = extracted.get(short, "")
        print(f"- {short}: {val or '(missing)'}")
    print()

    print("## IDEA STARTER (paste into idea.md; fill only concrete operational details)")
    print()
    print("# Idea")
    print()
    for field in FIELDS:
        short = field.split("(")[0].strip()
        current = extracted.get(short, "")
        print(f"- {field}: {current or '[fill]'}")
        print("  Guiding questions (answer only with verifiable, operational detail):")
        for q in field_questions(field):
            print(f"  - {q}")
        print()

    print("## SOFT CHANNEL ALIGNMENT HINTS (human verifies; from docs/channel.md)")
    print("- Problem should name a stall, start friction, or decision delay.")
    print("- Mechanism should read as a concrete system, default, cue, constraint, or checklist.")
    print("- Avoid guru motivation, income claims, or morning-routine flex.")
    print("- Promise: viewer can install one small default the same day.")
    print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- after fill: python3 tools/idea_full_check.py {p}")
    print(f"- plan: python3 tools/idea_labor_action_plan.py {p}")
    print(f"- then research start: python3 tools/research_one_stop_guide.py {p}")
    print(f"- or single next: python3 tools/next_best_action.py {p}")
    print()
    print("Paste the starter, fill only real operational details. Do not invent facts or claims.")
    print("Do not invent content. Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
