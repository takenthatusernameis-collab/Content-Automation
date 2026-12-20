#!/usr/bin/env python3
"""Print a soft suggested script outline from idea + research claims.

Reads idea.md (topic/problem/mechanism) and research.md/sources.md (sample claims).
Prints a structured outline skeleton with placeholders for concrete elements
(example, distinction, failure, test, location, number) and ready next commands.
Soft only; no invented prose, no writes, no secrets.
Reduces blank-page labor on the highest recurring stage (script draft).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


def extract_field(text: str, field: str) -> str:
    """Pull a simple key: value or ## Field section first line."""
    if not text:
        return ""
    # Key: value style
    m = re.search(rf"^{re.escape(field)}\s*[:|-]\s*(.+)$", text, re.MULTILINE | re.IGNORECASE)
    if m:
        return m.group(1).strip()[:120]
    # ## Field then next non-empty
    m = re.search(rf"^##\s*{re.escape(field)}\s*$\n([^#\n]+)", text, re.MULTILINE | re.IGNORECASE)
    if m:
        return m.group(1).strip()[:120]
    return ""


def extract_claims(text: str, limit: int = 6) -> list[str]:
    """Pull short claim-like lines from tables or bullets."""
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
                claims.append(parts[0][:80])
        elif line.startswith(("-", "*", "1.", "2.")) and len(line) > 15:
            claims.append(line.lstrip("-* 1234567890.").strip()[:80])
        if len(claims) >= limit:
            break
    return claims


def main() -> int:
    parser = argparse.ArgumentParser(description="Soft script outline skeleton from idea + sources (no invented prose)")
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("SCRIPT OUTLINE FROM SOURCES (soft skeleton; no invented prose)")
    print(f"Packet: {packet}")
    print("Soft only; placeholders only. Fill with real concrete elements.")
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
    claims = claims[:6]

    print("## EXTRACTED (from existing files)")
    print(f"- Topic: {topic or '(missing — run idea tools)'}")
    print(f"- Problem: {problem or '(missing)'}")
    print(f"- Mechanism: {mechanism or '(missing)'}")
    if claims:
        print("- Sample claims:")
        for c in claims:
            print(f"  - {c}")
    else:
        print("- Claims: none extracted (fill research first)")
    print()

    print("## SUGGESTED OUTLINE SKELETON (placeholders only)")
    print("1. Hook — [concrete surprising number or location related to topic]")
    print("2. Problem — restate the extracted problem with one distinction from the obvious alternative")
    print("3. Mechanism — explain the extracted mechanism; ground with one test or failure mode")
    if claims:
        print("4. Evidence — expand 2-3 of the sample claims above with sources already filled")
    else:
        print("4. Evidence — [add sourced claims first]")
    print("5. Example — one specific location/number/case that demonstrates the mechanism")
    print("6. Failure / edge — one concrete case where the mechanism does not hold")
    print("7. Payoff — what the viewer can now do or understand that they could not before")
    print("8. Close — soft CTA tied to the mechanism, not generic")
    print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- labor plan: python3 tools/script_labor_action_plan.py {p}")
    print(f"- concrete gaps: python3 tools/concrete_gap_filler.py {p}")
    print(f"- draft starter: python3 tools/draft_starter.py {p}")
    print(f"- after draft: python3 tools/script_concrete_elements_scan.py {p}")
    print()
    print("Do not invent facts. Only use real claims and concrete elements you can verify.")
    print("Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
