#!/usr/bin/env python3
"""Map extracted research claims to suggested script outline sections.

Reads idea.md + research.md/sources.md, extracts topic/problem/mechanism and sample claims,
then assigns each claim to a soft outline section (Evidence, Example, Failure, etc.)
with a short non-invented expansion note.
Soft only; no invented prose, no writes, no secrets.
Reduces claim-to-structure mapping labor on the highest recurring script stage.
"""

from __future__ import annotations

import argparse
import re
import sys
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


def extract_claims(text: str, limit: int = 8) -> list[str]:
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


def main() -> int:
    parser = argparse.ArgumentParser(description="Soft claim-to-section mapper for script outline (no invented prose)")
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("SCRIPT CLAIM TO SECTION MAPPER (soft; no invented prose)")
    print(f"Packet: {packet}")
    print("Maps existing claims to outline sections so expansion stays grounded.")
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
    claims = list(dict.fromkeys(claims))[:8]  # unique, limited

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
        print("Then: python3 tools/script_outline_from_sources.py", packet)
        return 0

    print("## CLAIM → SECTION MAP (soft assignment; adapt as needed)")
    for i, claim in enumerate(claims, 1):
        section = assign_section(claim)
        print(f"{i}. [{section}] {claim}")
        print(f"   Soft note: expand only with verifiable detail already in sources; do not invent numbers or cases.")
        print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- outline skeleton: python3 tools/script_outline_from_sources.py {p}")
    print(f"- draft starter: python3 tools/draft_starter.py {p}")
    print(f"- concrete gaps (after draft): python3 tools/concrete_gap_filler.py {p}")
    print()
    print("Use the map to place real claims into the matching outline sections.")
    print("Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
