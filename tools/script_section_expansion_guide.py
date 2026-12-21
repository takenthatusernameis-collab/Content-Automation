#!/usr/bin/env python3
"""Soft section expansion guide for explainer script drafts.

Reads idea.md + research.md/sources.md, groups claims by soft section
(same logic as script_claim_mapper.py / script_guided_draft_skeleton.py),
then for each major section prints:
- word-range target (from script_section_word_targets.py)
- assigned grounding claims
- mechanism-grounded non-invented expansion note
- 2-3 specific expansion questions/angles that stay within sourced detail

Soft only; no invented prose, no writes, no secrets.
Reduces "what to expand and how far" decision labor on the highest recurring
script stage by delivering focused, claim-grounded guidance per section in one command.
Complements script_guided_draft_skeleton.py and draft_expansion_coach.py.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

# Same targets as tools/script_section_word_targets.py / script_guided_draft_skeleton.py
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
    # Handle "field: value" or "- field: value" or "## field"
    m = re.search(rf"^(?:-\s*)?{re.escape(field)}\s*[:|-]\s*(.+)$", text, re.MULTILINE | re.IGNORECASE)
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


def expansion_questions(section: str, mechanism: str, claims: list[str]) -> list[str]:
    """Non-invented guiding questions that force use of existing claims/detail."""
    mech = mechanism or "the mechanism"
    base = {
        "Hook": [
            f"What single concrete number, location, or surprising detail about the topic makes the stall that {mech} solves immediately visible?",
            "Which sourced claim can be compressed into the first 20-35 words without adding new facts?",
        ],
        "Problem": [
            f"How does this claim demonstrate the stall or delay that {mech} is meant to address?",
            "What specific consequence for the viewer is already present in the sources?",
        ],
        "Mechanism": [
            f"What operational step or process does this claim illustrate about how {mech} works?",
            "Which sourced detail shows the mechanism in action without inventing intermediate steps?",
        ],
        "Evidence / Example": [
            f"What worked example or case already in the sources demonstrates {mech} producing the outcome?",
            "Which number or location from the claim can be kept exactly while showing the mechanism?",
        ],
        "Failure / edge": [
            f"What concrete case already sourced shows where {mech} does not hold or the stall returns?",
            "What boundary condition is stated in the existing claims?",
        ],
        "Payoff": [
            f"What can the viewer now do or understand because of {mech} that was not possible before?",
            "Which sourced outcome or capability should be restated without new claims?",
        ],
        "Close": [
            f"What soft next action is already implied by the mechanism or sources?",
            f"How can the close stay under 90 words while remaining tied to {mech}?",
        ],
        "Evidence": [
            f"What verifiable detail already in the sources supports this section?",
            f"Which claim can be expanded using only existing numbers or cases?",
        ],
    }
    qs = base.get(section, base["Evidence"])
    if claims:
        qs.append(f"Which of these claims ({len(claims)}) is the strongest grounding for this section, and what detail is already attached to it?")
    return qs[:3]


def target_str(section: str) -> str:
    lo, hi = TARGETS.get(section, (0, 0))
    if lo == 0:
        return "no hard target"
    mid = (lo + hi) // 2
    return f"{lo}–{hi} words (mid ~{mid})"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft per-section expansion guide with targets, claims, notes, and questions (no invented prose)"
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("SCRIPT SECTION EXPANSION GUIDE (soft; claim-grounded questions + targets; no invented prose)")
    print(f"Packet: {packet}")
    print("For each section: word target, grounding claims, note, and guiding questions.")
    print("Use while expanding a skeleton. Complements script_guided_draft_skeleton.py.")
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
        print("Then re-run this tool or script_guided_draft_skeleton.py.")
        return 0

    grouped: dict[str, list[str]] = defaultdict(list)
    for claim in claims:
        grouped[assign_section(claim)].append(claim)

    sections_order = [
        "Hook",
        "Problem",
        "Mechanism",
        "Evidence / Example",
        "Failure / edge",
        "Payoff",
        "Close",
    ]

    print("## SECTION GUIDES (expand within targets using only sourced detail)")
    print()

    for section in sections_order:
        sec_claims = grouped.get(section, [])
        # Map "Example or Evidence" and "Evidence" into Evidence / Example
        if section == "Evidence / Example":
            sec_claims = grouped.get("Example or Evidence", []) + grouped.get("Evidence", [])
        print(f"### {section}")
        print(f"Target: {target_str(section)}")
        if sec_claims:
            print("Grounding claims:")
            for c in sec_claims[:5]:
                print(f"- {c}")
        else:
            print("Grounding claims: (none assigned; use mechanism/problem context only)")
        print(f"Note: {expansion_note(section if section != 'Evidence / Example' else 'Example or Evidence', mechanism)}")
        print("Guiding questions (answer with existing detail only):")
        for q in expansion_questions(section, mechanism, sec_claims):
            print(f"- {q}")
        print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- skeleton with targets: python3 tools/script_guided_draft_skeleton.py {p}")
    print(f"- after expand: python3 tools/draft_expansion_coach.py {p}")
    print(f"- concrete gaps: python3 tools/concrete_gap_filler.py {p}")
    print(f"- quality: python3 tools/quality_scan.py {p}")
    print()
    print("Answer the questions with sourced claims and verifiable detail. Do not invent facts or pad.")
    print("Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
