#!/usr/bin/env python3
"""Soft combined metadata check: extraction, length/completeness, alignment flags, next actions.

Reads metadata_bundle.md, titles.md, description.md, tags.md if present.
Extracts title/description/tags, checks presence, length, placeholder status, tag count,
soft-matches against channel patterns (stall/system/default language), lists flags,
and prints recommended next tools.
Soft only; no invented content, no writes, no secrets.
Reduces metadata-stage inspection labor (1–3 min) that feeds the publish path.
Complements metadata_labor_action_plan.py and metadata_spotcheck_assistant.py.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# Soft channel alignment (from docs/channel.md; human verifies)
STALL_WORDS = ("stall", "start", "friction", "decide", "avoid", "default")
SYSTEM_WORDS = ("system", "default", "install", "cue", "constraint", "written", "process", "checklist")
OUT_OF_SCOPE = ("motivation", "guru", "income", "morning routine", "tool of the week")


def _extract_section(md: str, heading: str) -> str:
    pattern = rf"^## {re.escape(heading)}\s*\n(.*?)(?=\n## |\Z)"
    m = re.search(pattern, md, re.M | re.S)
    if not m:
        return ""
    body = m.group(1).strip()
    lines = [ln for ln in body.splitlines() if ln.strip() and not ln.strip().startswith("##")]
    return "\n".join(lines).strip()


def _first_line(text: str) -> str:
    for ln in text.splitlines():
        s = ln.strip()
        if s and not s.startswith("#") and not s.startswith("-"):
            return s
    return ""


def _is_placeholder(text: str) -> bool:
    low = text.lower()
    return any(k in low for k in ("template", "placeholder", "invented", "assumed", "guess", "replace with", "todo", "tbd"))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft combined metadata check: fields, lengths, placeholders, channel alignment, next actions (no invent)"
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("METADATA FULL CHECK (soft; extraction + length/completeness + alignment + next actions)")
    print(f"Packet: {packet}")
    print("Combines field extraction, length/placeholder/tag-count flags, soft channel-pattern matching, and next-tool recommendations.")
    print("Complements metadata_labor_action_plan.py and metadata_spotcheck_assistant.py. Use before publish prep.")
    print("=" * 76)
    print()

    bundle_path = packet / "metadata_bundle.md"
    titles_path = packet / "titles.md"
    desc_path = packet / "description.md"
    tags_path = packet / "tags.md"

    title = ""
    desc = ""
    tags = ""
    source = "none"

    if bundle_path.is_file():
        text = bundle_path.read_text(encoding="utf-8", errors="replace")
        title = _extract_section(text, "Title (Primary)") or _first_line(_extract_section(text, "Title"))
        desc = _extract_section(text, "Description")
        tags = _extract_section(text, "Tags")
        source = "metadata_bundle.md"
    else:
        if titles_path.is_file():
            text = titles_path.read_text(encoding="utf-8", errors="replace")
            title = _extract_section(text, "Primary") or _first_line(text)
            source = "titles.md"
        if desc_path.is_file():
            text = desc_path.read_text(encoding="utf-8", errors="replace")
            desc = _extract_section(text, "Suggested text") or text.strip()
            if source == "none":
                source = "description.md"
        if tags_path.is_file():
            text = tags_path.read_text(encoding="utf-8", errors="replace")
            tags = _extract_section(text, "Suggested tags") or text.strip()
            if source == "none":
                source = "tags.md"

    print(f"## SOURCE: {source}")
    print()

    flags = []
    print("## EXTRACTED FIELDS")
    if title:
        tlen = len(title)
        print(f"- Title ({tlen} chars): {title[:90]}{'...' if tlen > 90 else ''}")
        if _is_placeholder(title):
            flags.append("title_placeholder")
        if tlen > 100:
            flags.append("title_over_100")
        elif tlen > 70:
            flags.append("title_long")
        elif tlen < 20:
            flags.append("title_short")
    else:
        print("- Title: missing")
        flags.append("missing_title")

    if desc:
        dlen = len(desc)
        print(f"- Description ({dlen} chars): {desc[:90]}{'...' if dlen > 90 else ''}")
        if _is_placeholder(desc):
            flags.append("desc_placeholder")
        if dlen < 50:
            flags.append("desc_short")
        elif dlen > 5000:
            flags.append("desc_over_limit")
    else:
        print("- Description: missing")
        flags.append("missing_desc")

    tag_list = []
    if tags:
        tag_list = [t.strip() for t in re.split(r"[,\n]", tags) if t.strip()]
        print(f"- Tags ({len(tag_list)}): {', '.join(tag_list[:8])}{'...' if len(tag_list) > 8 else ''}")
        if any(_is_placeholder(t) for t in tag_list):
            flags.append("tags_placeholder")
        if len(tag_list) < 3:
            flags.append("few_tags")
        if len(tag_list) > 30:
            flags.append("many_tags")
    else:
        print("- Tags: missing")
        flags.append("missing_tags")
    print()

    # Soft alignment on title + desc
    combined = (title + " " + desc).lower()
    alignment_flags = []
    if combined and not any(w in combined for w in STALL_WORDS):
        alignment_flags.append("title_or_desc_may_not_name_stall_friction")
    if combined and not any(w in combined for w in SYSTEM_WORDS):
        alignment_flags.append("title_or_desc_may_not_read_as_concrete_system")
    if any(w in combined for w in OUT_OF_SCOPE):
        alignment_flags.append("possible_out_of_scope_language")

    print("## COMPLETENESS / LENGTH FLAGS")
    if flags:
        for f in flags:
            print(f"- {f}")
    else:
        print("- No strong length or presence flags")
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
    if flags:
        print(f"- metadata plan: python3 tools/metadata_labor_action_plan.py {p}")
        print(f"- spotcheck: python3 tools/metadata_spotcheck_assistant.py {p}")
    print(f"- alignment scan: python3 tools/metadata_alignment_scan.py {p}")
    print(f"- description length: python3 tools/description_length_check.py {p}")
    print("- re-run this after edits")
    print()
    print("Align with docs/channel.md voice. Do not invent titles, descriptions, or tags.")
    print("Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
