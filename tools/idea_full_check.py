#!/usr/bin/env python3
"""Soft combined idea / topic check: field extraction, completeness, alignment flags, next actions.

Reads idea.md (if present). Extracts key fields, checks presence/length, soft-matches against channel patterns
(systems/stall/default language from docs/channel.md), lists issues, and prints recommended next tools.
Soft only; no invented content, no writes, no secrets.
Reduces idea-stage inspection labor (2–5 min) that feeds the high-labor research and script stages.
Complements idea_labor_action_plan.py and idea_spotcheck_assistant.py.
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

# Soft channel alignment keywords (from docs/channel.md; human verifies)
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
        description="Soft combined idea check: fields, completeness, channel alignment, next actions (no invent)"
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("IDEA FULL CHECK (soft; fields + completeness + channel alignment + next actions)")
    print(f"Packet: {packet}")
    print("Combines field extraction, length/completeness flags, soft channel-pattern matching, and next-tool recommendations.")
    print("Complements idea_labor_action_plan.py and idea_spotcheck_assistant.py. Use before research or script.")
    print("=" * 76)
    print()

    idea_path = packet / "idea.md"
    if not idea_path.is_file():
        print("## IDEA FILE: missing")
        print("(no idea.md — required before research/script)")
        print()
        print("## RECOMMENDED NEXT")
        print(f"- scaffold or draft: python3 tools/next_topic.py then new_packet.py")
        print(f"- or apply from queue: python3 tools/apply_idea.py {packet}")
        print("- do not invent WORDS")
        print()
        print("Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
        return 0

    text = idea_path.read_text(encoding="utf-8", errors="replace")
    print(f"## IDEA FILE: {idea_path.name} (present)")
    print()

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
            short.append(f"{short_name} ({len(value)} chars)")

    print("## EXTRACTED FIELDS")
    for name, val in extracted.items():
        status = "missing" if not val else f"{len(val)} chars"
        preview = (val[:70] + "...") if len(val) > 70 else val
        print(f"- {name}: {status} | {preview or '(empty)'}")
    print()

    # Soft alignment
    problem = extracted.get("problem", "").lower()
    mechanism = extracted.get("mechanism", "").lower()
    topic = extracted.get("topic", "").lower()
    alignment_flags = []
    if problem and not any(w in problem for w in STALL_WORDS):
        alignment_flags.append("problem_may_not_name_stall_friction")
    if mechanism and not any(w in mechanism for w in SYSTEM_WORDS):
        alignment_flags.append("mechanism_may_not_read_as_concrete_system")
    if any(w in (topic + " " + problem + " " + mechanism) for w in OUT_OF_SCOPE):
        alignment_flags.append("possible_out_of_scope_language")

    print("## COMPLETENESS FLAGS")
    if missing:
        print(f"- Missing fields: {', '.join(missing)}")
    if short:
        print(f"- Short fields: {', '.join(short)}")
    if not missing and not short:
        print("- All key fields present and reasonably long")
    print()

    print("## SOFT CHANNEL ALIGNMENT FLAGS (human verifies)")
    if alignment_flags:
        for f in alignment_flags:
            print(f"- {f}")
    else:
        print("- No obvious misalignment with channel patterns (stall / system / default language)")
    print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    if missing or short:
        print(f"- idea plan: python3 tools/idea_labor_action_plan.py {p}")
        print(f"- spotcheck: python3 tools/idea_spotcheck_assistant.py {p}")
    print(f"- research full check (once idea solid): python3 tools/research_full_check.py {p}")
    print(f"- apply idea dry-run: python3 tools/apply_idea.py {p}")
    print("- next queued topic: python3 tools/next_topic.py")
    print("- re-run this after filling fields")
    print()
    print("Fill against docs/channel.md. Do not invent content or scaffold without instruction.")
    print("Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
