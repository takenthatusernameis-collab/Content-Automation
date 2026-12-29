#!/usr/bin/env python3
"""Prioritized Metadata-stage action list that aggregates soft signals.

Extracts title, description, and tags from metadata_bundle.md / titles.md /
description.md / tags.md. Reports presence, lengths, placeholders, tag count,
and soft channel-alignment flags. Outputs a ranked list of the top 3–5
highest-leverage next actions with the exact tool command to run.

Soft only: no invented metadata, no writes, no generation, no API, no secrets.
Reduces decision labor on the Metadata stage (1–3 min) that feeds the publish path
by collapsing multiple sequential checks into one prioritized package.
Complements metadata_one_stop_guide.py and metadata_labor_action_plan.py.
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
        description="Prioritized soft action list for the Metadata stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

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

    print("METADATA PRIORITY ACTIONS (soft ranked list; no invented metadata)")
    print(f"Packet: {packet}")
    print(f"Source: {source}")
    print("Aggregates title/desc/tags presence, lengths, placeholders, tag count, and alignment flags.")
    print("Reduces sequential check + decision labor on the Metadata stage that feeds the publish path.")
    print("=" * 76)
    print()

    actions: list[tuple[int, str, str]] = []  # (priority, description, tool)

    if not title and not desc and not tags:
        actions.append((100, "No metadata candidates — create titles.md / description.md / tags.md or metadata_bundle.md", "python3 tools/metadata_one_stop_guide.py"))

    if not title:
        actions.append((95, "Title missing — add primary title (prefer 40–60 chars)", "python3 tools/metadata_one_stop_guide.py"))
    else:
        tlen = len(title)
        if _is_placeholder(title):
            actions.append((90, "Title appears placeholder — replace with concrete channel-aligned wording", "python3 tools/metadata_labor_action_plan.py"))
        if tlen > 100:
            actions.append((85, f"Title {tlen} chars > 100 (YouTube hard limit) — shorten", "python3 tools/metadata_spotcheck_assistant.py"))
        elif tlen > 70:
            actions.append((60, f"Title {tlen} chars long (soft) — consider tightening", "python3 tools/metadata_spotcheck_assistant.py"))
        elif tlen < 20:
            actions.append((65, f"Title {tlen} chars short — expand for clarity", "python3 tools/metadata_spotcheck_assistant.py"))

    if not desc:
        actions.append((80, "Description missing — add useful description (50+ chars)", "python3 tools/metadata_one_stop_guide.py"))
    else:
        dlen = len(desc)
        if _is_placeholder(desc):
            actions.append((75, "Description appears placeholder — replace with concrete content", "python3 tools/metadata_labor_action_plan.py"))
        if dlen < 50:
            actions.append((70, f"Description {dlen} chars short — expand with value and keywords", "python3 tools/metadata_spotcheck_assistant.py"))
        elif dlen > 5000:
            actions.append((70, f"Description {dlen} chars over limit — trim", "python3 tools/metadata_spotcheck_assistant.py"))

    tag_list = []
    if tags:
        tag_list = [t.strip() for t in re.split(r"[,\n]", tags) if t.strip()]
        if any(_is_placeholder(t) for t in tag_list):
            actions.append((60, "Some tags appear placeholder — replace with relevant terms", "python3 tools/metadata_labor_action_plan.py"))
        if len(tag_list) < 3:
            actions.append((55, f"Only {len(tag_list)} tags — aim for 5–15 relevant ones", "python3 tools/metadata_spotcheck_assistant.py"))
        if len(tag_list) > 30:
            actions.append((50, f"{len(tag_list)} tags (high) — prune to useful set", "python3 tools/metadata_spotcheck_assistant.py"))
    else:
        actions.append((65, "Tags missing — add 5–15 relevant tags", "python3 tools/metadata_one_stop_guide.py"))

    combined = (title + " " + desc).lower()
    if combined and not any(w in combined for w in STALL_WORDS):
        actions.append((40, "Weak stall/friction/default alignment — review against channel voice", "python3 tools/metadata_alignment_scan.py"))
    if combined and not any(w in combined for w in SYSTEM_WORDS):
        actions.append((35, "Weak system/process/checklist alignment — review against channel voice", "python3 tools/metadata_alignment_scan.py"))
    if any(w in combined for w in OUT_OF_SCOPE):
        actions.append((45, "Out-of-scope language detected — remove motivation/guru/income framing", "python3 tools/metadata_alignment_scan.py"))

    if title and desc and tags and not any(a[0] >= 50 for a in actions):
        actions.append((10, "Soft flags clear; confirm human spot-check of voice/alignment then proceed", "python3 tools/metadata_one_stop_guide.py"))

    # Sort by priority descending, take top 5
    actions.sort(key=lambda x: -x[0])
    top = actions[:5]

    print("## TOP PRIORITY ACTIONS (highest leverage first)")
    if not top:
        print("- No major soft flags. Focus on human confirmation of voice and alignment.")
        print(f"  next: python3 tools/metadata_labor_action_plan.py {packet}")
    else:
        for i, (_, desc_text, tool) in enumerate(top, 1):
            print(f"{i}. {desc_text}")
            print(f"   next: {tool} {packet}")
    print()

    print("## RECOMMENDED FULL PATH")
    print(f"- one-stop starter: python3 tools/metadata_one_stop_guide.py {packet}")
    print(f"- labor plan: python3 tools/metadata_labor_action_plan.py {packet}")
    print(f"- spotcheck: python3 tools/metadata_spotcheck_assistant.py {packet}")
    print(f"- alignment: python3 tools/metadata_alignment_scan.py {packet}")
    print()
    print("Soft only. Do not invent title/description/tags. Primary remaining human gate remains OAuth secrets while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
