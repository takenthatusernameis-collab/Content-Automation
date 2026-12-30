#!/usr/bin/env python3
"""Prioritized Idea-stage action list that aggregates soft signals.

Reads idea.md (if present). Checks presence, missing/short fields, and soft
channel-alignment flags (stall/system language). Outputs a ranked list of the
top 3–5 highest-leverage next actions with the exact tool command to run.

Soft only: no invented content or fields, no writes, no generation, no API,
no secrets. Reduces decision labor on the Idea stage (2–5 min) that feeds
research and the highest-labor script stage by collapsing multiple sequential
checks into one prioritized package.
Complements idea_one_stop_guide.py and idea_full_check.py.
"""

from __future__ import annotations

import argparse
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
OUT_OF_SCOPE = ("motivation", "guru", "income", "morning routine", "tool of the week")


def _extract_field(text: str, field: str) -> str:
    needle = f"- {field}:"
    for line in text.splitlines():
        if line.startswith(needle):
            return line.split(":", 1)[1].strip()
    return ""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prioritized soft action list for the Idea stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    idea_path = packet / "idea.md"
    has_idea = idea_path.is_file()

    print("IDEA PRIORITY ACTIONS (soft ranked list; no invented content or fields)")
    print(f"Packet: {packet}")
    print("Aggregates idea presence, field completeness, length, and soft alignment flags.")
    print("Reduces sequential check + decision labor on the Idea stage that feeds research and script.")
    print("=" * 76)
    print()

    actions: list[tuple[int, str, str]] = []  # (priority, description, tool)

    if not has_idea:
        actions.append((100, "idea.md missing — create or apply an idea first before research/script", "python3 tools/idea_one_stop_guide.py"))
        actions.append((90, "Scaffold new packet or draft from next topic (do not invent WORDS)", "python3 tools/next_topic.py"))
    else:
        text = idea_path.read_text(encoding="utf-8", errors="replace")
        extracted = {}
        missing = []
        short = []
        for field in FIELDS:
            value = _extract_field(text, field)
            short_name = field.split("(")[0].strip()
            extracted[short_name] = value
            if not value:
                missing.append(short_name)
            elif len(value) < 12:
                short.append(short_name)

        if missing:
            actions.append((85, f"Missing fields: {', '.join(missing)} — fill against channel patterns", "python3 tools/idea_one_stop_guide.py"))
        if short:
            actions.append((75, f"Short fields: {', '.join(short)} — expand with concrete operational detail", "python3 tools/idea_spotcheck_assistant.py"))

        problem = extracted.get("problem", "").lower()
        mechanism = extracted.get("mechanism", "").lower()
        topic = extracted.get("topic", "").lower()
        if problem and not any(w in problem for w in STALL_WORDS):
            actions.append((70, "Problem may not clearly name stall/start friction — refine for channel alignment", "python3 tools/idea_full_check.py"))
        if mechanism and not any(w in mechanism for w in SYSTEM_WORDS):
            actions.append((65, "Mechanism may not read as concrete system/default — refine", "python3 tools/idea_full_check.py"))
        combined = topic + " " + problem + " " + mechanism
        if any(w in combined for w in OUT_OF_SCOPE):
            actions.append((60, "Possible out-of-scope language (motivation/guru/income) — human review", "python3 tools/idea_spotcheck_assistant.py"))

        if not missing and not short:
            actions.append((40, "Fields look complete; run full check then proceed to research", "python3 tools/idea_full_check.py"))
            actions.append((30, "Idea solid; start research one-stop", "python3 tools/research_one_stop_guide.py"))

    if not any(a[0] >= 50 for a in actions):
        actions.append((20, "Technical signals clear; focus on human sensory review of operational clarity", "python3 tools/idea_one_stop_guide.py"))
        actions.append((10, "Confirm human approval of idea then proceed to research", "python3 tools/research_one_stop_guide.py"))

    # Sort by priority descending, take top 5
    actions.sort(key=lambda x: -x[0])
    top = actions[:5]

    print("## TOP PRIORITY ACTIONS (highest leverage first)")
    if not top:
        print("- No major soft flags. Focus on human confirmation of idea quality and channel fit.")
        print(f"  next: python3 tools/idea_one_stop_guide.py {packet}")
    else:
        for i, (_, desc_text, tool) in enumerate(top, 1):
            print(f"{i}. {desc_text}")
            print(f"   next: {tool} {packet}")
    print()

    print("## RECOMMENDED FULL PATH")
    print(f"- one-stop starter: python3 tools/idea_one_stop_guide.py {packet}")
    print(f"- full check: python3 tools/idea_full_check.py {packet}")
    print(f"- spotcheck: python3 tools/idea_spotcheck_assistant.py {packet}")
    print(f"- labor plan: python3 tools/idea_labor_action_plan.py {packet}")
    print(f"- then research: python3 tools/research_one_stop_guide.py {packet}")
    print()
    print("Soft only. Do not invent content or fields. Primary remaining human gate remains OAuth secrets while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
