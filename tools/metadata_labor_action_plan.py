#!/usr/bin/env python3
"""Print a prioritized action plan for the metadata stage.

Parses existing title/description/tags candidates in a packet (does not invent or rewrite).
Surfaces soft flags for missing, length issues, too few/many tags, placeholders.
Produces one focused prioritized list with concrete actions and copy-paste next commands.
Soft informational only.

Reduces recurring human minutes on Metadata (title/desc/tags/chapters/comment) (est. 1-3 min)
by replacing free-form file inspection with a prioritized plan that compounds across every
future packet. Does not call YouTube, does not encode, does not write files.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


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
        description="Prioritized soft action plan for metadata stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("METADATA LABOR ACTION PLAN (soft prioritized flags + actions; metadata stage)")
    print(f"Packet: {packet}")
    print("Sources: metadata_bundle.md, titles.md, description.md, tags.md (if present)")
    print("Soft only; no invent, no write. Sensory and channel voice remain human.")
    print("Hard gates remain: metadata_alignment_scan.py, publish_brief locks, youtube_upload dry-run.")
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

    print(f"Source: {source}")
    flags = []
    priority_items = []

    # Title
    if not title:
        flags.append("missing_title")
        priority_items.append((3, "missing_title", "No title candidate found"))
    else:
        tlen = len(title)
        print(f"Title ({tlen} chars): {title[:100]}{'...' if tlen > 100 else ''}")
        if _is_placeholder(title):
            flags.append("title_placeholder")
            priority_items.append((3, "title_placeholder", "Title appears placeholder"))
        if tlen > 100:
            flags.append("title_over_100")
            priority_items.append((2, "title_over_100", f"Title {tlen} > 100 chars"))
        elif tlen > 70:
            flags.append("title_long")
            priority_items.append((1, "title_long", f"Title {tlen} > 70 (soft long)"))
        elif tlen < 20:
            flags.append("title_short")
            priority_items.append((1, "title_short", f"Title {tlen} < 20 (soft short)"))

    # Description
    if not desc:
        flags.append("missing_desc")
        priority_items.append((3, "missing_desc", "No description candidate found"))
    else:
        dlen = len(desc)
        print(f"Description ({dlen} chars): {desc[:120]}{'...' if dlen > 120 else ''}")
        if _is_placeholder(desc):
            flags.append("desc_placeholder")
            priority_items.append((2, "desc_placeholder", "Description appears placeholder"))
        if dlen < 50:
            flags.append("desc_short")
            priority_items.append((2, "desc_short", f"Description {dlen} < 50 chars"))
        elif dlen > 5000:
            flags.append("desc_over_limit")
            priority_items.append((2, "desc_over_limit", f"Description {dlen} > 5000"))

    # Tags
    if not tags:
        flags.append("missing_tags")
        priority_items.append((2, "missing_tags", "No tags candidate found"))
    else:
        tag_list = [t.strip() for t in re.split(r"[,\n]", tags) if t.strip()]
        print(f"Tags ({len(tag_list)}): {', '.join(tag_list[:10])}{'...' if len(tag_list) > 10 else ''}")
        if any(_is_placeholder(t) for t in tag_list):
            flags.append("tags_placeholder")
            priority_items.append((2, "tags_placeholder", "Some tags appear placeholder"))
        if len(tag_list) < 3:
            flags.append("few_tags")
            priority_items.append((1, "few_tags", f"Only {len(tag_list)} tags"))
        if len(tag_list) > 30:
            flags.append("many_tags")
            priority_items.append((1, "many_tags", f"{len(tag_list)} tags (soft high)"))

    if not title and not desc and not tags:
        print("No metadata candidates found.")

    flag_str = ", ".join(flags) if flags else "none"
    print()
    print(f"Soft flags: {flag_str}")
    print()

    print("## PRIORITIZED ACTIONS (highest priority first; soft only)")
    if priority_items:
        priority_items.sort(key=lambda x: -x[0])
        for prio, kind, desc in priority_items[:6]:
            print(f"- {desc}")
            if kind == "missing_title":
                print("  Action: add a primary title to titles.md or metadata_bundle.md (prefer 40-60 chars).")
            elif kind == "missing_desc":
                print("  Action: add a description (at least 50+ chars, include keywords naturally).")
            elif kind == "missing_tags":
                print("  Action: add 5-15 relevant tags to tags.md or metadata_bundle.md.")
            elif kind == "title_placeholder" or kind == "desc_placeholder" or kind == "tags_placeholder":
                print("  Action: replace placeholder text with concrete channel-aligned content.")
            elif kind == "title_over_100":
                print("  Action: shorten title to <=100 characters (YouTube limit).")
            elif kind == "desc_short":
                print("  Action: expand description with more value, keywords, and call-to-action.")
            elif kind == "desc_over_limit":
                print("  Action: trim description under 5000 characters.")
            elif kind == "few_tags":
                print("  Action: add more relevant tags (aim for 5-15).")
            else:
                print("  Action: review and correct the flagged item against channel voice.")
    else:
        print("- No strong soft flags. Focus on human sensory review of voice and alignment.")
    print()

    print("## RECOMMENDED NEXT (copy-paste ready)")
    p = str(packet)
    print(f"- structured list: python3 tools/metadata_spotcheck_assistant.py {p}")
    print(f"- alignment scan: python3 tools/metadata_alignment_scan.py {p}")
    print()
    print("These targets reduce free-form metadata file inspection time. Prefer concrete actions.")
    print("Soft only; human still verifies. Prefer the human OAuth step for publish once local gates pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
