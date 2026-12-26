#!/usr/bin/env python3
"""One-stop soft guide for metadata readiness and spot-check.

Extracts title, description, and tags from metadata_bundle.md / titles.md /
description.md / tags.md. Reports presence, lengths, placeholder status,
tag count, and soft channel-alignment flags. Prints a copy-paste readiness /
spot-check checklist with guiding questions for presence/generation, technical
quality (length/completeness), sensory/channel quality (voice, clarity, alignment),
and human verification.
Soft only; no invented metadata, no writes, no generation, no API, no secrets.

Reduces sequential tool runs and decision labor on the Metadata stage (1–3 min)
that feeds the publish path by delivering a complete starting package.
Complements metadata_full_check.py and metadata_labor_action_plan.py.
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
        description="One-stop soft guide for metadata (no invent, no write, no generate)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("METADATA ONE-STOP GUIDE (soft; copy-paste ready; no invented metadata)")
    print(f"Packet: {packet}")
    print("Combines existing state + readiness/spot-check checklist + guiding questions + next commands.")
    print("Reduces sequential runs on the Metadata stage that feeds the publish path.")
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

    print("## EXTRACTED STATE")
    print(f"- Source: {source}")
    flags = []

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

    combined = (title + " " + desc).lower()
    if combined and not any(w in combined for w in STALL_WORDS):
        flags.append("weak_stall_alignment")
    if combined and not any(w in combined for w in SYSTEM_WORDS):
        flags.append("weak_system_alignment")
    if any(w in combined for w in OUT_OF_SCOPE):
        flags.append("out_of_scope_language")

    print(f"- Flags: {', '.join(flags) if flags else 'none'}")
    print()

    print("## COPY-PASTE READINESS / SPOT-CHECK CHECKLIST")
    print("Use this as a starting package. Answer the guiding questions, then run the next commands.")
    print()
    print("### 1. Presence / generation")
    print("- [ ] Title present and not a placeholder?")
    print("  Guiding: Does the title clearly name the problem or mechanism? Is it specific rather than generic?")
    print("- [ ] Description present and useful?")
    print("  Guiding: Does the description expand the title with concrete steps or constraints without inventing claims?")
    print("- [ ] Tags present and relevant?")
    print("  Guiding: Are there 3–15 tags that a viewer might actually search? Avoid stuffing.")
    print()
    print("### 2. Technical quality (length / completeness)")
    print("- [ ] Title length reasonable (roughly 20–70 chars preferred; under 100 hard)?")
    print("- [ ] Description not too short or over limit?")
    print("- [ ] Tag count in a useful range?")
    print()
    print("### 3. Sensory / channel quality (voice, clarity, alignment)")
    print("- [ ] Language matches channel (stall / system / default / process / checklist style)?")
    print("  Guiding: Would a viewer who knows the channel recognize this as belonging here?")
    print("- [ ] Free of out-of-scope framing (motivation, guru, income, etc.)?")
    print("- [ ] Title and description reinforce the same mechanism?")
    print()
    print("### 4. Human verification")
    print("- [ ] Spot-checked against script.md and idea.md for factual alignment?")
    print("- [ ] Ready for publish.md / youtube_upload dry-run?")
    print()
    print("## NEXT COMMANDS (soft)")
    print(f"python3 tools/metadata_full_check.py {packet}")
    print(f"python3 tools/metadata_labor_action_plan.py {packet}")
    print(f"python3 tools/metadata_alignment_scan.py {packet}")
    print("python3 tools/next_best_action.py  # or unified views")
    print()
    print("Soft only. Do not invent title/description/tags. Human decides final wording.")
    print("Hard gates remain unchanged.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
