#!/usr/bin/env python3
"""Soft metadata review assistant for focused human review on the Metadata stage.

Aggregates soft signals: title/description/tags presence, lengths, placeholder status,
tag count, and basic channel-alignment flags. Surfaces a prioritized list of review
items so a human can focus the wording/alignment spot-check instead of running
multiple separate tools.

Soft only: no invented metadata; no writes; no generation; no API.
Reduces sequential inspection + decision labor on metadata review (compounding for every future packet).
Complements metadata_one_stop_guide.py, metadata_priority_actions.py, and metadata_full_check.py.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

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
        description="Soft aggregated review signals for Metadata stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("METADATA REVIEW ASSISTANT (soft; focused review signals only)")
    print(f"Packet: {packet}")
    print("Aggregates title/desc/tags presence, lengths, placeholders, alignment. No invented metadata.")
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

    print("## READINESS")
    print(f"- Source: {source}")

    flags = []
    tlen = len(title) if title else 0
    dlen = len(desc) if desc else 0
    tag_list = [t.strip() for t in re.split(r"[,\n]", tags) if t.strip()] if tags else []

    print(f"- Title: {'yes (' + str(tlen) + ' chars)' if title else 'NO'}")
    if title and _is_placeholder(title):
        flags.append("title_placeholder")
    if tlen > 100:
        flags.append("title_over_100")
    elif tlen > 70 and tlen > 0:
        flags.append("title_long")
    elif 0 < tlen < 20:
        flags.append("title_short")

    print(f"- Description: {'yes (' + str(dlen) + ' chars)' if desc else 'NO'}")
    if desc and _is_placeholder(desc):
        flags.append("desc_placeholder")
    if 0 < dlen < 50:
        flags.append("desc_short")
    elif dlen > 5000:
        flags.append("desc_over_limit")

    print(f"- Tags: {'yes (' + str(len(tag_list)) + ')' if tag_list else 'NO'}")
    if any(_is_placeholder(t) for t in tag_list):
        flags.append("tags_placeholder")
    if 0 < len(tag_list) < 3:
        flags.append("few_tags")
    if len(tag_list) > 30:
        flags.append("many_tags")

    combined = (title + " " + desc).lower()
    if combined and not any(w in combined for w in STALL_WORDS):
        flags.append("weak_stall_alignment")
    if combined and not any(w in combined for w in SYSTEM_WORDS):
        flags.append("weak_system_alignment")
    if any(w in combined for w in OUT_OF_SCOPE):
        flags.append("out_of_scope_language")

    print(f"- Flags: {', '.join(flags) if flags else 'none'}")
    print()

    print("## PRIORITIZED REVIEW")
    priorities = []
    if not title:
        priorities.append("1. Missing title; generate or place via metadata tools or titles.md")
    elif "title_placeholder" in flags:
        priorities.append("2. Title looks like a placeholder; replace with specific mechanism wording")
    elif "title_over_100" in flags:
        priorities.append("3. Title over 100 chars; shorten for YouTube display")
    elif "title_short" in flags or "title_long" in flags:
        priorities.append("4. Title length outside preferred 20-70 range; refine")
    if not desc:
        priorities.append("5. Missing description; generate or place via description.md")
    elif "desc_placeholder" in flags:
        priorities.append("6. Description looks like a placeholder; expand with concrete steps")
    elif "desc_short" in flags:
        priorities.append("7. Description very short; expand usefully without inventing claims")
    if not tag_list:
        priorities.append("8. Missing tags; generate or place 3-15 relevant tags")
    elif "few_tags" in flags:
        priorities.append("9. Few tags; add more searchable terms related to the mechanism")
    elif "many_tags" in flags:
        priorities.append("10. Many tags; trim to avoid stuffing")
    if "weak_stall_alignment" in flags or "weak_system_alignment" in flags:
        priorities.append("11. Weak channel alignment (stall/system/process language); strengthen")
    if "out_of_scope_language" in flags:
        priorities.append("12. Out-of-scope language detected; remove motivation/guru/income framing")
    if not priorities:
        priorities.append("Basic soft signals clear. Focus human wording and alignment confirmation against script.")

    for p in priorities[:7]:
        print(f"- {p}")
    print()

    print("## NOTES")
    print("- Soft signals only. Human still owns final wording and factual alignment.")
    print(f"- For one-stop checklist: python3 tools/metadata_one_stop_guide.py {packet}")
    print(f"- For full check: python3 tools/metadata_full_check.py {packet}")
    print("- Do not invent title/description/tags. Primary remaining human gate: python3 tools/oauth_complete_guide.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
