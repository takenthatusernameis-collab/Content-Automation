#!/usr/bin/env python3
"""Generate a soft copy-pasteable draft.md skeleton with claims pre-placed by section.

Reads idea.md + research.md/sources.md, groups claims by soft section (same logic
as script_claim_mapper.py / script_claim_expander.py), then prints a markdown
skeleton suitable for pasting into draft.md. Sections include the claims as
bullets plus mechanism-grounded non-invented expansion notes and placeholders
for concrete elements. Soft only; no invented prose, no writes, no secrets.
Reduces claim-to-draft transfer and blank-page labor on the highest recurring
script stage by delivering a ready structured starting point.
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
        description="Soft draft skeleton with claims pre-placed by section (no invented prose)"
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("SCRIPT DRAFT SKELETON FROM CLAIMS (soft; paste into draft.md; no invented prose)")
    print(f"Packet: {packet}")
    print("Groups claims into sections with notes and placeholders. Copy-paste ready.")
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
        print("Then re-run this tool.")
        return 0

    grouped: dict[str, list[str]] = defaultdict(list)
    for claim in claims:
        grouped[assign_section(claim)].append(claim)

    print("## DRAFT.MD SKELETON (copy below into draft.md; expand with real detail)")
    print()
    print("# Draft")
    print()
    print("## Hook")
    print("WORDS:")
    print(f"[concrete surprising number or location related to {topic or 'the topic'}]")
    print()
    print("## Problem")
    print("WORDS:")
    print(f"[restate: {problem or 'the stall'}]")
    if "Problem" in grouped:
        print()
        print("Grounding claims:")
        for c in grouped["Problem"]:
            print(f"- {c}")
        print(f"Note: {expansion_note('Problem', mechanism)}")
    print()
    print("## Mechanism")
    print("WORDS:")
    print(f"[explain how {mechanism or 'the mechanism'} works]")
    if "Mechanism" in grouped:
        print()
        print("Grounding claims:")
        for c in grouped["Mechanism"]:
            print(f"- {c}")
        print(f"Note: {expansion_note('Mechanism', mechanism)}")
    print()
    print("## Evidence / Example")
    print("WORDS:")
    print("[worked example with sourced number/location]")
    if "Example or Evidence" in grouped or "Evidence" in grouped:
        print()
        print("Grounding claims:")
        for sec in ("Example or Evidence", "Evidence"):
            for c in grouped.get(sec, []):
                print(f"- {c}")
        print(f"Note: {expansion_note('Example or Evidence', mechanism)}")
    print()
    print("## Failure / edge")
    print("WORDS:")
    print("[one concrete case where the mechanism does not hold]")
    if "Failure / edge" in grouped:
        print()
        print("Grounding claims:")
        for c in grouped["Failure / edge"]:
            print(f"- {c}")
        print(f"Note: {expansion_note('Failure / edge', mechanism)}")
    print()
    print("## Payoff")
    print("WORDS:")
    print("[what the viewer can now do or understand]")
    print()
    print("## Close")
    print("WORDS:")
    print("[soft CTA tied to the mechanism]")
    print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- expander detail: python3 tools/script_claim_expander.py {p}")
    print(f"- outline: python3 tools/script_outline_from_sources.py {p}")
    print(f"- after paste & expand: python3 tools/concrete_gap_filler.py {p}")
    print(f"- quality: python3 tools/quality_scan.py {p}")
    print()
    print("Paste the skeleton into draft.md, expand using only sourced claims and verifiable detail.")
    print("Do not invent facts. Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
