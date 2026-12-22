#!/usr/bin/env python3
"""Soft combined research check: claims, source fill status, unused in draft, next actions.

Reads research.md, sources.md, idea.md, draft.md if present.
Extracts claims, detects unfilled Source columns, soft-matches against draft WORDS,
lists unused claims, and prints recommended next tools.
Soft only; no invented sources or content, no writes, no secrets.
Reduces research-stage inspection and claim-to-draft transfer labor that feeds the highest recurring script stage.
Complements research_labor_action_plan.py and research_gap_filler.py.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

def extract_claims(text: str, limit: int = 15) -> list[str]:
    if not text:
        return []
    claims = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("|-") or line.startswith("#"):
            continue
        if "|" in line:
            parts = [p.strip() for p in line.split("|") if p.strip()]
            if parts and len(parts[0]) > 10 and not parts[0].lower().startswith(("claim", "source", "topic")):
                claims.append(parts[0][:120])
        elif line.startswith(("-", "*", "1.", "2.", "3.")) and len(line) > 20:
            cleaned = line.lstrip("-* 1234567890.").strip()
            if len(cleaned) > 15:
                claims.append(cleaned[:120])
        if len(claims) >= limit:
            break
    return list(dict.fromkeys(claims))

def extract_unfilled_sources(text: str) -> list[str]:
    if not text:
        return []
    lines = text.splitlines()
    unfilled = []
    in_table = False
    source_col = -1
    header_seen = False
    for line in lines:
        if "|" in line and not header_seen and ("source" in line.lower()):
            parts = [p.strip() for p in line.split("|")]
            for i, p in enumerate(parts):
                if "source" in p.lower() and "fill" not in p.lower():
                    source_col = i
                    in_table = True
                    header_seen = True
                    break
            continue
        if in_table and source_col >= 0 and "|" in line and not line.strip().startswith("|-"):
            parts = [p.strip() for p in line.split("|")]
            if len(parts) > source_col:
                src = parts[source_col]
                if not src or src.lower() in ("", "-", "(fill)", "fill", "tbd", "todo", "placeholder", "fixture"):
                    claim_part = next((p for p in parts if p and len(p) > 5 and "source" not in p.lower()), "row")
                    unfilled.append(f"{claim_part[:70]} (source empty/placeholder)")
    return unfilled

def parse_draft_words(text: str) -> str:
    words = []
    in_words = False
    for line in text.splitlines():
        if line.strip().upper().startswith("WORDS:"):
            in_words = True
            rest = line.split(":", 1)[1].strip() if ":" in line else ""
            if rest:
                words.append(rest)
        elif in_words and line.strip() and not line.startswith("VISUAL:"):
            words.append(line.strip())
        elif line.strip().startswith("VISUAL:") or line.startswith("## "):
            in_words = False
    return " ".join(words).lower()

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft combined research check: claims, source fill, unused in draft, next actions (no invent)"
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("RESEARCH FULL CHECK (soft; claims + source fill + unused in draft; no invented sources)")
    print(f"Packet: {packet}")
    print("Combines claim extraction, unfilled source detection, soft unused-in-draft matching, and next actions.")
    print("Complements research_labor_action_plan.py and research_gap_filler.py. Use before or during script draft.")
    print("=" * 76)
    print()

    idea = packet / "idea.md"
    research = packet / "research.md"
    sources = packet / "sources.md"
    draft = packet / "draft.md"
    script = packet / "script.md"

    topic = ""
    if idea.is_file():
        idea_text = idea.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"^(?:-\s*)?(?:topic|Title)\s*[:|-]\s*(.+)$", idea_text, re.MULTILINE | re.IGNORECASE)
        if m:
            topic = m.group(1).strip()[:100]

    print("## EXTRACTED CONTEXT")
    print(f"- Topic: {topic or '(missing)'}")
    print()

    claims: list[str] = []
    for f in (research, sources):
        if f.is_file():
            claims.extend(extract_claims(f.read_text(encoding="utf-8", errors="replace")))
    claims = list(dict.fromkeys(claims))[:15]

    unfilled: list[str] = []
    for f in (research, sources):
        if f.is_file():
            unfilled.extend(extract_unfilled_sources(f.read_text(encoding="utf-8", errors="replace")))

    print(f"## CLAIMS FOUND: {len(claims)}")
    if claims:
        for c in claims[:8]:
            print(f"- {c}")
        if len(claims) > 8:
            print(f"- ... and {len(claims)-8} more")
    else:
        print("(none detected \u2014 research may be prose-only or missing)")
    print()

    print(f"## UNFILLED / PLACEHOLDER SOURCES: {len(unfilled)}")
    if unfilled:
        for u in unfilled[:6]:
            print(f"- {u}")
        if len(unfilled) > 6:
            print(f"- ... and {len(unfilled)-6} more")
    else:
        print("(none obvious, or no tables)")
    print()

    draft_text = ""
    if draft.is_file():
        draft_text = parse_draft_words(draft.read_text(encoding="utf-8", errors="replace"))
    elif script.is_file():
        draft_text = parse_draft_words(script.read_text(encoding="utf-8", errors="replace"))

    unused = []
    if draft_text and claims:
        for c in claims:
            key = c.lower()[:25]
            if key not in draft_text:
                unused.append(c)
    elif claims and not draft_text:
        unused = claims  # all unused if no draft

    print("## UNUSED CLAIMS (soft substring match vs draft/script WORDS)")
    if unused:
        for c in unused[:8]:
            print(f"- {c}")
        if len(unused) > 8:
            print(f"- ... and {len(unused)-8} more")
    else:
        print("(none detected, or no claims/draft)")
    print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    if not research.is_file() and not sources.is_file():
        print(f"- start research package: python3 tools/research_package_starter.py {p}")
    if unfilled:
        print(f"- gap filler: python3 tools/research_gap_filler.py {p}")
    print(f"- research plan: python3 tools/research_labor_action_plan.py {p}")
    print(f"- claim table: python3 tools/claim_source_table.py {p}")
    if draft.is_file() or script.is_file():
        print(f"- draft full check: python3 tools/script_draft_full_check.py {p}")
    print("- re-run this after filling sources or expanding draft")
    print()
    print("Fill only real verifiable sources. Do not invent citations or claims.")
    print("Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
