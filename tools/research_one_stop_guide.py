#!/usr/bin/env python3
"""One-stop soft guide for starting and completing research/sources.

Extracts idea context, existing claims, unfilled sources, groups claims by
suggested sections, and prints a copy-paste research starter with claim
placeholders, source-filling questions, and concrete-element notes.
Soft only; no invented sources or claims, no writes, no API, no secrets.

Reduces sequential tool runs and decision labor on the research stage
(4–8 min) that feeds the highest-labor script stage by delivering a complete
starting package in one command. Complements research_full_check.py,
research_gap_filler.py, and claim_source_table.py.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path


def extract_field(text: str, field: str) -> str:
    if not text:
        return ""
    m = re.search(rf"^{re.escape(field)}\s*[:|-]\s*(.+)$", text, re.MULTILINE | re.IGNORECASE)
    if m:
        return m.group(1).strip()[:160]
    m = re.search(rf"^##\s*{re.escape(field)}\s*$\n([^#\n]+)", text, re.MULTILINE | re.IGNORECASE)
    if m:
        return m.group(1).strip()[:160]
    return ""


def extract_claims(text: str, limit: int = 12) -> list[str]:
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


def assign_section(claim: str) -> str:
    c = claim.lower()
    if any(w in c for w in ("fail", "does not", "break", "edge", "exception", "without")):
        return "Failure / edge"
    if any(w in c for w in ("example", "case", "location", "city", "number", "percent", "%", "test")):
        return "Evidence / Example"
    if any(w in c for w in ("mechanism", "how", "works", "process", "step")):
        return "Mechanism"
    if any(w in c for w in ("problem", "stall", "delay", "issue")):
        return "Problem"
    return "Evidence"


def source_questions(section: str, mechanism: str) -> list[str]:
    mech = mechanism or "the mechanism"
    qs = {
        "Problem": [
            f"What concrete evidence shows the stall or delay before {mech}?",
            "Which source number, location, or case documents the problem cost?",
        ],
        "Mechanism": [
            f"What operational steps of {mech} are already described in sources?",
            "Which claim supports a precise action rather than a general slogan?",
        ],
        "Evidence / Example": [
            "Which sourced number, percent, or named case demonstrates the mechanism?",
            "What detail must remain exact so the example stays verifiable?",
        ],
        "Failure / edge": [
            f"What concrete case shows where {mech} does not hold or breaks?",
            "Which source detail prevents over-claiming the mechanism?",
        ],
    }
    return qs.get(section, ["Fill only with a real verifiable source already identified."])


def main() -> int:
    parser = argparse.ArgumentParser(
        description="One-stop soft guide for research/sources start and fill (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("RESEARCH ONE-STOP GUIDE (soft; copy-paste ready; no invented sources or claims)")
    print(f"Packet: {packet}")
    print("Combines context + existing claims + unfilled detection + starter structure + questions.")
    print("Reduces sequential runs on the research stage that feeds script.")
    print("=" * 76)
    print()

    idea = packet / "idea.md"
    research = packet / "research.md"
    sources = packet / "sources.md"

    topic = problem = mechanism = ""
    if idea.is_file():
        idea_text = idea.read_text(encoding="utf-8", errors="replace")
        topic = extract_field(idea_text, "topic") or extract_field(idea_text, "Title")
        problem = extract_field(idea_text, "problem") or extract_field(idea_text, "Problem")
        mechanism = extract_field(idea_text, "mechanism") or extract_field(idea_text, "Mechanism")

    claims: list[str] = []
    unfilled: list[str] = []
    for f in (research, sources):
        if f.is_file():
            text = f.read_text(encoding="utf-8", errors="replace")
            claims.extend(extract_claims(text))
            unfilled.extend(extract_unfilled_sources(text))
    claims = list(dict.fromkeys(claims))[:12]

    print("## EXTRACTED CONTEXT")
    print(f"- Topic: {topic or '(missing)'}")
    print(f"- Problem: {problem or '(missing)'}")
    print(f"- Mechanism: {mechanism or '(missing)'}")
    print(f"- Claims found: {len(claims)}")
    print(f"- Unfilled/placeholder sources: {len(unfilled)}")
    print()

    if not idea.is_file():
        print("No idea.md. Create or apply an idea first.")
        print()
        print("Recommended: python3 tools/idea_labor_action_plan.py", packet)
        print("Then re-run this tool.")
        return 0

    grouped: dict[str, list[str]] = defaultdict(list)
    for claim in claims:
        grouped[assign_section(claim)].append(claim)

    print("## RESEARCH STARTER (paste into research.md or sources.md; fill only real sources)")
    print()
    print("# Research / Claims")
    print()
    print(f"Topic: {topic or '[fill from idea]'}")
    print(f"Problem: {problem or '[fill from idea]'}")
    print(f"Mechanism: {mechanism or '[fill from idea]'}")
    print()

    sections = ["Problem", "Mechanism", "Evidence / Example", "Failure / edge"]
    for sec in sections:
        print(f"## {sec}")
        relevant = grouped.get(sec, [])
        if relevant:
            print("Existing claims (keep source if already filled; otherwise add real source):")
            for c in relevant:
                print(f"- {c} | [source: URL or citation]")
            print()
        else:
            print("- [claim grounded in idea mechanism] | [source: real URL or citation]")
            print()
        print("Source-filling questions (answer only with verifiable sources):")
        for q in source_questions(sec, mechanism):
            print(f"- {q}")
        print()
        print("Concrete-element notes (fill only from real sources):")
        print("- [number, percent, or quantity]")
        print("- [location, named case, or institution]")
        print("- [operational detail already present]")
        print()

    if unfilled:
        print("## DETECTED UNFILLED (sample; address these first)")
        for u in unfilled[:6]:
            print(f"- {u}")
        print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- after fill: python3 tools/research_full_check.py {p}")
    print(f"- gaps: python3 tools/research_gap_filler.py {p}")
    print(f"- claim table: python3 tools/claim_source_table.py {p}")
    print(f"- then script start: python3 tools/script_one_stop_guide.py {p}")
    print(f"- or single next: python3 tools/next_best_action.py {p}")
    print()
    print("Paste the starter, fill only real verifiable sources and claims. Do not invent citations.")
    print("Do not invent facts. Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
