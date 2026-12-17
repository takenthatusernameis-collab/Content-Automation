#!/usr/bin/env python3
"""Print a prioritized soft action plan for the idea / topic stage.

Checks for idea.md presence and basic field completeness (topic, problem, mechanism, etc.)
in a packet (does not invent content). Surfaces soft flags for missing or short fields
and recommends concrete next commands (apply_idea, next_topic, spotcheck).
Soft informational only; reduces recurring human minutes on idea review that feeds
the high-labor research and script stages.
Does not call YouTube, does not encode, does not write files, does not poll secrets.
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


def _extract_field(text: str, field: str) -> str:
    needle = f"- {field}:"
    for line in text.splitlines():
        if line.startswith(needle):
            return line.split(":", 1)[1].strip()
    return ""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prioritized soft action plan for idea/topic stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("IDEA LABOR ACTION PLAN (soft prioritized idea / topic review; no invent)")
    print(f"Packet: {packet}")
    print("Source: idea.md (if present)")
    print("Soft only; no invent, no write, no secrets, no dispatch.")
    print("Hard gates remain: apply_idea.py dry-run, queue locks, topic status.")
    print("=" * 76)
    print()

    idea_path = packet / "idea.md"
    flags = []
    priority_items = []

    if not idea_path.is_file():
        flags.append("missing_idea.md")
        priority_items.append((3, "missing_idea", "No idea.md (required before research/script)"))
        print("Idea file: missing")
        print("  (scaffold with new_packet.py or draft from next_topic.py)")
    else:
        text = idea_path.read_text(encoding="utf-8", errors="replace")
        print(f"Idea file: {idea_path.name} (present)")
        extracted = {}
        for field in FIELDS:
            value = _extract_field(text, field)
            short = field.split("(")[0].strip()
            extracted[short] = value
            if not value:
                flags.append(f"missing_{short.replace(' ', '_')}")
                priority_items.append((2, f"missing_{short}", f"Missing or empty field: {short}"))
            elif len(value) < 10:
                flags.append(f"{short.replace(' ', '_')}_short")
                priority_items.append((1, f"short_{short}", f"Field '{short}' is very short ({len(value)} chars)"))
            else:
                print(f"  {short}: {len(value)} chars")

        # Soft niche alignment (from channel patterns; human verifies)
        problem = extracted.get("problem", "").lower()
        mechanism = extracted.get("mechanism", "").lower()
        if problem and not any(w in problem for w in ("start", "stall", "list", "morning", "decide")):
            flags.append("problem_may_not_name_stall")
            priority_items.append((1, "problem_align", "Problem may not clearly name the stall/start friction"))
        if mechanism and not any(w in mechanism for w in ("install", "default", "cue", "constraint", "written", "system")):
            flags.append("mechanism_may_not_be_system")
            priority_items.append((1, "mech_align", "Mechanism may not read as a concrete system/default"))

    flag_str = ", ".join(flags) if flags else "none"
    print()
    print(f"Soft flags: {flag_str}")
    print()

    print("## PRIORITIZED ACTIONS (highest priority first; soft only)")
    if priority_items:
        priority_items.sort(key=lambda x: -x[0])
        for prio, kind, desc in priority_items[:6]:
            print(f"- {desc}")
            if "missing_idea" in kind:
                print("  Action: run python3 tools/next_topic.py then new_packet.py; or apply from queue. Do not invent WORDS.")
            elif "missing_" in kind or "_short" in kind:
                print("  Action: fill the field in idea.md against docs/channel.md. Then re-run this plan or idea_spotcheck_assistant.py.")
            else:
                print("  Action: refine against channel voice; human verifies. Do not invent.")
    else:
        print("- No strong soft flags. Idea fields look present.")
        print("- Prefer research_labor_action_plan.py next, then script.")
    print()

    print("## RECOMMENDED NEXT (copy-paste ready)")
    p = str(packet)
    print(f"- idea spotcheck: python3 tools/idea_spotcheck_assistant.py {p}")
    print(f"- apply idea (dry-run): python3 tools/apply_idea.py {p}")
    print("- next queued topic: python3 tools/next_topic.py")
    print(f"- research plan: python3 tools/research_labor_action_plan.py {p}")
    print()
    print("This plan reduces free-form idea inspection time that feeds high-labor stages.")
    print("Soft only; human still verifies. Do not invent content or scaffold without instruction.")
    print("Primary remaining step remains human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
