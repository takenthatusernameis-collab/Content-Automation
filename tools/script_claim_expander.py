#!/usr/bin/env python3
"""Expand mapped research claims into soft section-level guidance.

Reads idea.md + research.md/sources.md, groups claims by soft section assignment
(same logic as script_claim_mapper.py), then for each section prints the claims
plus a non-invented expansion note grounded in the packet mechanism.
Soft only; no invented prose, no writes, no secrets.
Reduces claim-to-draft transfer and expansion labor on the highest recurring script stage.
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
        return m.group(1).strip()[:120]
    m = re.search(rf"^##\s*{re.escape(field)}\s*$\n([^#\n]+)", text, re.MULTILINE | re.IGNORECASE)
    if m:
        return m.group(1).strip()[:120]
    return ""


def extract_claims(text: str, limit: int = 10) -> list[str]:
    if not text:
        return []
    claims = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("|-") or line.startswith("#"):
            continue
        if "|" in line:
            parts = [p.strip() for p in line.split("|") if p.strip()]
            if parts and len(parts[0]) > 10 and not parts[0].lower().startswith("claim"):
                claims.append(parts[0][:100])
        elif line.startswith(("-", "*", "1.", "2.", "3.")) and len(line) > 15:
            claims.append(line.lstrip("-* 1234567890.").strip()[:100])
        if len(claims) >= limit:
            break
    return claims


def assign_section(claim: str) -> str:
    c = claim.lower()
    if any(w in c for w in ("fail", "does not", "break", "edge", "exception", "without")):
        return "Failure / edge"
    if any(w in c for w in ("example", "case", "location", "city", "number", "percent", "%", "test")):
        return "Example or Evidence"
    if any(w in c for w in ("mechanism", "how", "works", "process", "step")):
        return "Mechanism"
    if any(w in c for w in ("problem", "stall", "delay", "issue")):
        return "Problem"
    return "Evidence"


def expansion_note(section: str, mechanism: str) -> str:
    mech = mechanism or "the packet mechanism"
    notes = {
        "Failure / edge": f"Show one concrete case where {mech} does not hold or the stall returns. Use only details already in sources.",
        "Example or Evidence": f"Place the claim inside a worked example that demonstrates {mech} in action. Keep numbers and locations exactly as sourced.",
        "Mechanism": f"Explain how {mech} works using this claim as support. Stay operational; no new steps.",
        "Problem": f"Restate the problem using this claim as evidence of the stall that {mech} addresses.",
        "Evidence": f"Support the section with this claim. Expand only with verifiable detail already present; do not invent.",
    }
    return notes.get(section, notes["Evidence"])


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft claim expander: group mapped claims by section with grounded expansion notes"
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("SCRIPT CLAIM EXPANDER (soft; grouped by section; no invented prose)")
    print(f"Packet: {packet}")
    print("Groups claims from the mapper into sections and gives non-invented expansion notes.")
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
    for f in (research, sources):
        if f.is_file():
            claims.extend(extract_claims(f.read_text(encoding="utf-8", errors="replace")))
    claims = list(dict.fromkeys(claims))[:10]

    print("## EXTRACTED CONTEXT")
    print(f"- Topic: {topic or '(missing)'}")
    print(f"- Problem: {problem or '(missing)'}")
    print(f"- Mechanism: {mechanism or '(missing)'}")
    print(f"- Claims found: {len(claims)}")
    print()

    if not claims:
        print("No claims extracted. Fill research.md or sources.md first.")
        print()
        print("Recommended: python3 tools/research_gap_filler.py", packet)
        print("Then: python3 tools/script_claim_mapper.py", packet)
        return 0

    grouped: dict[str, list[str]] = defaultdict(list)
    for claim in claims:
        grouped[assign_section(claim)].append(claim)

    print("## SECTION EXPANSION GUIDANCE (soft; adapt; do not invent)")
    order = ["Problem", "Mechanism", "Example or Evidence", "Failure / edge", "Evidence"]
    for section in order:
        if section not in grouped:
            continue
        print(f"### {section}")
        note = expansion_note(section, mechanism)
        print(f"Note: {note}")
        for claim in grouped[section]:
            print(f"- Claim: {claim}")
        print()

    # Any remaining
    for section, items in grouped.items():
        if section not in order:
            print(f"### {section}")
            print(f"Note: {expansion_note(section, mechanism)}")
            for claim in items:
                print(f"- Claim: {claim}")
            print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- claim map: python3 tools/script_claim_mapper.py {p}")
    print(f"- outline skeleton: python3 tools/script_outline_from_sources.py {p}")
    print(f"- draft starter: python3 tools/draft_starter.py {p}")
    print(f"- concrete gaps (after draft): python3 tools/concrete_gap_filler.py {p}")
    print()
    print("Use the grouped notes to expand real claims inside the matching outline sections.")
    print("Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
