#!/usr/bin/env python3
"""Prioritized research-stage action list that aggregates soft signals.

Reads idea.md, research.md / sources.md for claims and unfilled sources.
Outputs a ranked list of the top 3–5 highest-leverage next actions
with the exact tool command to run.

Soft only: no invented sources or claims, no writes, no API, no secrets.
Reduces decision labor on the research stage (4–8 min) that feeds the
highest-labor script stage by collapsing multiple sequential checks
into one prioritized package.
Complements research_one_stop_guide.py, research_gap_filler.py,
and claim_source_table.py.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


def extract_claims(text: str, limit: int = 20) -> list[str]:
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
        elif line.startswith(("-", "*", "1.", "2.", "3.")) and len(line) > 15:
            claims.append(line.lstrip("-* 1234567890.").strip()[:120])
        if len(claims) >= limit:
            break
    return list(dict.fromkeys(claims))


def extract_unfilled_sources(text: str) -> list[str]:
    if not text:
        return []
    unfilled = []
    in_table = False
    source_col = -1
    header_seen = False
    for line in text.splitlines():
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


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prioritized soft action list for the research / sources stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    idea = packet / "idea.md"
    research = packet / "research.md"
    sources = packet / "sources.md"

    has_idea = idea.is_file()
    has_research = research.is_file() or sources.is_file()

    claims: list[str] = []
    unfilled: list[str] = []
    for f in (research, sources):
        if f.is_file():
            text = f.read_text(encoding="utf-8", errors="replace")
            claims.extend(extract_claims(text))
            unfilled.extend(extract_unfilled_sources(text))
    claims = list(dict.fromkeys(claims))
    claim_count = len(claims)
    unfilled_count = len(unfilled)

    print("RESEARCH PRIORITY ACTIONS (soft ranked list; no invented sources or claims)")
    print(f"Packet: {packet}")
    print("Aggregates idea presence, research/sources presence, claim count, and unfilled sources.")
    print("Reduces sequential check + decision labor on the research stage that feeds script.")
    print("=" * 76)
    print()

    actions: list[tuple[int, str, str]] = []  # (priority, description, tool)

    if not has_idea:
        actions.append((100, "Create or apply an idea first (idea.md missing)", "python3 tools/idea_one_stop_guide.py"))
    else:
        if not has_research:
            actions.append((90, "Generate research starter from idea (no research.md or sources.md)", "python3 tools/research_one_stop_guide.py"))
        if unfilled_count > 0:
            actions.append((80, f"Fill {unfilled_count} unfilled/placeholder sources (do not invent)", "python3 tools/research_gap_filler.py"))
        if claim_count < 4:
            actions.append((70, f"Expand claims (currently ~{claim_count}; aim for grounded problem/mechanism/evidence/failure)", "python3 tools/research_one_stop_guide.py"))
        if has_research and unfilled_count == 0 and claim_count >= 4:
            actions.append((40, "Research looks filled; run full check then proceed to script", "python3 tools/research_full_check.py"))

    # Sort by priority descending, take top 5
    actions.sort(key=lambda x: -x[0])
    top = actions[:5]

    print("## TOP PRIORITY ACTIONS (highest leverage first)")
    if not top:
        print("- No major soft flags. Focus on claim grounding and human verification of sources.")
        print(f"  next: python3 tools/research_labor_action_plan.py {packet}")
    else:
        for i, (_, desc, tool) in enumerate(top, 1):
            print(f"{i}. {desc}")
            print(f"   next: {tool} {packet}")
    print()

    print("## RECOMMENDED FULL PATH")
    print(f"- one-stop starter: python3 tools/research_one_stop_guide.py {packet}")
    print(f"- gap filler: python3 tools/research_gap_filler.py {packet}")
    print(f"- claim table: python3 tools/claim_source_table.py {packet}")
    print(f"- full check: python3 tools/research_full_check.py {packet}")
    print()
    print("Soft only. Do not invent sources or citations. Primary remaining human gate remains OAuth secrets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
