#!/usr/bin/env python3
"""Soft research review assistant for focused human review on the research stage.

Aggregates soft signals: idea presence, research/sources presence, claim count,
unfilled source rows, soft unused claims vs draft/script WORDS, and basic
alignment with idea mechanism/problem.
Surfaces a prioritized list of review items so a human can focus source fill
and grounding check instead of running multiple separate tools.

Soft only: no invented sources or claims; no writes; no generation; no API.
Reduces sequential inspection + decision labor on research review (compounding
for every future packet). Complements research_full_check.py, research_gap_filler.py,
and claim_source_table.py.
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


def extract_field(text: str, field: str) -> str:
    if not text:
        return ""
    m = re.search(rf"^{re.escape(field)}\s*[:|-]\s*(.+)$", text, re.MULTILINE | re.IGNORECASE)
    if m:
        return m.group(1).strip()[:100]
    return ""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft aggregated review signals for research stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("RESEARCH REVIEW ASSISTANT (soft; focused review signals only)")
    print(f"Packet: {packet}")
    print("Aggregates idea, claims, unfilled sources, unused-in-draft, alignment. No invented sources.")
    print("=" * 76)
    print()

    idea = packet / "idea.md"
    research = packet / "research.md"
    sources = packet / "sources.md"
    draft = packet / "draft.md"
    script = packet / "script.md"

    has_idea = idea.is_file()
    has_research = research.is_file() or sources.is_file()

    topic = problem = mechanism = ""
    if has_idea:
        idea_text = idea.read_text(encoding="utf-8", errors="replace")
        topic = extract_field(idea_text, "topic") or extract_field(idea_text, "Title")
        problem = extract_field(idea_text, "problem") or extract_field(idea_text, "Problem")
        mechanism = extract_field(idea_text, "mechanism") or extract_field(idea_text, "Mechanism")

    claims: list[str] = []
    unfilled: list[str] = []
    research_text = ""
    for f in (research, sources):
        if f.is_file():
            text = f.read_text(encoding="utf-8", errors="replace")
            research_text += " " + text.lower()
            claims.extend(extract_claims(text))
            unfilled.extend(extract_unfilled_sources(text))
    claims = list(dict.fromkeys(claims))[:15]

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
        unused = claims

    # Soft alignment
    align_notes = []
    if has_idea and research_text:
        if mechanism and mechanism.lower()[:20] not in research_text:
            align_notes.append("mechanism term not obviously present in research/sources")
        if problem and problem.lower()[:20] not in research_text:
            align_notes.append("problem term not obviously present in research/sources")
    elif not has_idea:
        align_notes.append("no idea.md to align against")

    print("## READINESS")
    print(f"- idea.md: {'yes' if has_idea else 'NO'}")
    print(f"- research.md or sources.md: {'yes' if has_research else 'NO'}")
    print(f"- Claims extracted: {len(claims)}")
    print(f"- Unfilled/placeholder sources: {len(unfilled)}")
    print(f"- Unused claims (soft vs draft/script): {len(unused)}")
    if topic:
        print(f"- Topic: {topic}")
    print()

    print("## PRIORITIZED REVIEW")
    priorities = []
    if not has_idea:
        priorities.append("1. Create or apply idea.md first (idea_one_stop_guide.py)")
    if not has_research:
        priorities.append("2. Start research package (research_one_stop_guide.py or research_package_starter.py)")
    if unfilled:
        priorities.append(f"3. Fill {len(unfilled)} unfilled source rows (research_gap_filler.py; only real sources)")
    if unused and draft_text:
        priorities.append(f"4. Review {len(unused)} claims not obviously used in draft/script WORDS")
    elif unused and not draft_text:
        priorities.append("5. Claims exist but no draft/script yet; transfer after script start")
    if align_notes:
        priorities.append("6. Confirm research covers idea mechanism/problem (soft term check)")
    if has_research and not unfilled and not unused:
        priorities.append("Basic soft signals clear. Human still verifies every source is real and exact.")
    if not priorities:
        priorities.append("All basic soft signals clear. Run research_full_check.py for confirmation.")

    for p in priorities[:6]:
        print(f"- {p}")
    print()

    print("## NOTES")
    print("- Soft signals only. Human still owns source verification and exact grounding.")
    print(f"- For full extraction: python3 tools/research_full_check.py {packet}")
    print("- Primary remaining human gate: python3 tools/oauth_complete_guide.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
