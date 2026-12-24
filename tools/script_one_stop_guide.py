#!/usr/bin/env python3
"""One-stop soft guide for starting and expanding the script draft.

Combines context extraction, claim-grouped skeleton with word targets,
per-section expansion questions, concrete-element placeholders, and
recommended next tools into a single output. Soft only; no invented prose,
no writes, no API, no secrets.

Reduces sequential tool runs and decision labor on the highest recurring
script stage (6–18 min) by delivering a complete starting package in one
command. Complements script_guided_draft_skeleton.py, script_section_expansion_guide.py,
and script_draft_full_check.py.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

TARGETS = {
    "Hook": (20, 35),
    "Problem": (140, 220),
    "Mechanism": (250, 380),
    "Evidence / Example": (280, 420),
    "Failure / edge": (140, 220),
    "Payoff": (90, 160),
    "Close": (40, 90),
}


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
            if parts and len(parts[0]) > 10 and not parts[0].lower().startswith("claim"):
                claims.append(parts[0][:120])
        elif line.startswith(("-", "*", "1.", "2.", "3.")) and len(line) > 15:
            claims.append(line.lstrip("-* 1234567890.").strip()[:120])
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


def expansion_questions(section: str, mechanism: str) -> list[str]:
    mech = mechanism or "the mechanism"
    qs = {
        "Hook": [
            "What concrete number, location, or surprising detail opens the stall?",
            "How does this immediately connect to the viewer's daily friction?",
        ],
        "Problem": [
            f"How does the stall show up before {mech} is applied?",
            "What specific cost or delay is already evidenced in sources?",
        ],
        "Mechanism": [
            f"What are the operational steps of {mech} using only sourced claims?",
            "Where does the claim support a precise action rather than a slogan?",
        ],
        "Evidence / Example": [
            "Which sourced number or case demonstrates the mechanism in action?",
            "What detail must stay exact so the example remains verifiable?",
        ],
        "Failure / edge": [
            f"What concrete case shows where {mech} does not hold?",
            "Which source detail prevents over-claiming?",
        ],
        "Payoff": [
            "What can the viewer now do differently after understanding the mechanism?",
            "How is the payoff tied only to details already present?",
        ],
        "Close": [
            "What soft next step follows from the mechanism without inventing a CTA?",
        ],
    }
    return qs.get(section, ["Expand only with verifiable detail already in sources."])


def main() -> int:
    parser = argparse.ArgumentParser(
        description="One-stop soft guide for script draft start and expansion (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("SCRIPT ONE-STOP GUIDE (soft; copy-paste ready; no invented prose)")
    print(f"Packet: {packet}")
    print("Combines context + skeleton + targets + questions + placeholders.")
    print("Reduces sequential runs on the highest-labor script stage.")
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
    claims = list(dict.fromkeys(claims))[:12]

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

    print("## DRAFT STARTER (paste into draft.md; expand with sourced detail only)")
    print()
    print("# Draft")
    print()
    sections = ["Hook", "Problem", "Mechanism", "Evidence / Example", "Failure / edge", "Payoff", "Close"]
    for sec in sections:
        lo, hi = TARGETS.get(sec, (0, 0))
        mid = (lo + hi) // 2 if lo else 0
        print(f"## {sec}")
        print("WORDS:")
        if sec == "Hook":
            print(f"[concrete surprising number or location related to {topic or 'the topic'}]")
        elif sec == "Problem":
            print(f"[restate: {problem or 'the stall'}]")
        elif sec == "Mechanism":
            print(f"[explain how {mechanism or 'the mechanism'} works]")
        elif sec == "Evidence / Example":
            print("[worked example with sourced number/location]")
        elif sec == "Failure / edge":
            print("[one concrete case where the mechanism does not hold]")
        elif sec == "Payoff":
            print("[what the viewer can now do or understand]")
        else:
            print("[soft CTA tied to the mechanism]")
        if lo:
            print(f"<!-- Target: {lo}–{hi} words (mid ~{mid}). Expand with concrete detail; do not pad. -->")
        print()
        relevant = []
        if sec == "Evidence / Example":
            relevant = grouped.get("Example or Evidence", []) + grouped.get("Evidence", [])
        else:
            relevant = grouped.get(sec, [])
        if relevant:
            print("Grounding claims:")
            for c in relevant:
                print(f"- {c}")
            print()
        print("Expansion questions (answer only with sourced detail):")
        for q in expansion_questions(sec, mechanism):
            print(f"- {q}")
        print()
        print("Concrete-element placeholders (fill only from sources):")
        print("- [number or percent from sources]")
        print("- [location or named case from sources]")
        print("- [operational step already present in claims]")
        print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- after expand: python3 tools/script_draft_full_check.py {p}")
    print(f"- concrete gaps: python3 tools/concrete_gap_filler.py {p}")
    print(f"- quality: python3 tools/quality_scan.py {p}")
    print(f"- or single next: python3 tools/next_best_action.py {p}")
    print()
    print("Paste the starter into draft.md, expand using only sourced claims and verifiable detail.")
    print("Do not invent facts. Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
