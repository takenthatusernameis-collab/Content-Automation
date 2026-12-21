#!/usr/bin/env python3
"""Soft draft progress checker for explainer script drafts.

Reads draft.md (or falls back to skeleton guidance), idea.md, research.md/sources.md.
Parses sections under ## headings, counts WORDS content per section,
compares to soft word-range targets (same as script_section_word_targets / guided skeleton),
lists unused claims, and for short or ungrounded sections prints the same mechanism-grounded
expansion note + guiding questions as script_section_expansion_guide.py.

Soft only; no invented prose, no writes, no secrets.
Reduces mid-draft \"how much more and which claims still unused\" checking and decision labor
on the highest recurring script stage by delivering a single progress report with next actions.
Complements script_section_expansion_guide.py and script_guided_draft_skeleton.py.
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

# Map common draft headings to target keys
HEADING_MAP = {
    "hook": "Hook",
    "payoff promise": "Payoff",
    "payoff": "Payoff",
    "problem": "Problem",
    "mechanism": "Mechanism",
    "evidence": "Evidence / Example",
    "example": "Evidence / Example",
    "failure": "Failure / edge",
    "edge": "Failure / edge",
    "close": "Close",
    "cta": "Close",
    "beat 1": "Problem",
    "beat 2": "Mechanism",
    "beat 3": "Failure / edge",
    "beat 4": "Evidence / Example",
}


def extract_field(text: str, field: str) -> str:
    if not text:
        return ""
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


def parse_draft_sections(text: str) -> list[tuple[str, str]]:
    """Return list of (mapped_section_or_heading, words_content)."""
    sections = []
    current_heading = None
    current_words = []
    in_words = False
    for line in text.splitlines():
        if line.startswith("## "):
            if current_heading is not None:
                sections.append((current_heading, " ".join(current_words).strip()))
            current_heading = line[3:].strip()
            current_words = []
            in_words = False
        elif line.strip().upper().startswith("WORDS:"):
            in_words = True
            rest = line.split(":", 1)[1].strip() if ":" in line else ""
            if rest:
                current_words.append(rest)
        elif in_words and line.strip() and not line.startswith("VISUAL:") and not line.startswith("*"):
            current_words.append(line.strip())
        elif line.strip().startswith("VISUAL:") or (line.startswith("*") and not line.startswith("**")):
            in_words = False
    if current_heading is not None:
        sections.append((current_heading, " ".join(current_words).strip()))
    return sections


def map_heading(heading: str) -> str:
    h = heading.lower()
    for key, val in HEADING_MAP.items():
        if key in h:
            return val
    return heading  # fallback to raw


def word_count(text: str) -> int:
    return len(re.findall(r"\b\w+\b", text))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft draft progress checker: word counts vs targets, unused claims, next expansion questions (no invented prose)"
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("SCRIPT DRAFT PROGRESS CHECKER (soft; counts + unused claims + questions; no invented prose)")
    print(f"Packet: {packet}")
    print("Parses draft.md WORDS sections, compares to targets, flags unused claims, prints guiding questions for short/ungrounded sections.")
    print("Complements script_section_expansion_guide.py. Use mid-draft to decide what to expand next.")
    print("=" * 76)
    print()

    idea = packet / "idea.md"
    research = packet / "research.md"
    sources = packet / "sources.md"
    draft = packet / "draft.md"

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

    if not draft.is_file():
        print("No draft.md found. Start with a skeleton.")
        print()
        print(f"Recommended: python3 tools/script_guided_draft_skeleton.py {packet}")
        print(f"Then: python3 tools/script_section_expansion_guide.py {packet}")
        return 0

    draft_text = draft.read_text(encoding="utf-8", errors="replace")
    sections = parse_draft_sections(draft_text)

    if not sections:
        print("No ## sections with WORDS: found in draft.md. Check format.")
        return 0

    print("## DRAFT SECTION PROGRESS")
    print()
    total_words = 0
    used_claims = set()
    short_sections = []

    for heading, words in sections:
        mapped = map_heading(heading)
        wc = word_count(words)
        total_words += wc
        lo, hi = TARGETS.get(mapped, (0, 0))
        status = "ok"
        if lo > 0:
            if wc < lo:
                status = "SHORT"
                short_sections.append((mapped, heading, wc, lo, hi))
            elif wc > hi * 1.2:
                status = "LONG"
        # simple claim usage: substring match (soft)
        for c in claims:
            if c.lower()[:20] in words.lower():
                used_claims.add(c)
        print(f"### {heading} → {mapped}")
        print(f"Words: {wc}  Target: {target_str(mapped)}  Status: {status}")
        if words:
            preview = words[:80].replace("\n", " ") + ("..." if len(words) > 80 else "")
            print(f"Preview: {preview}")
        print()

    print(f"## TOTAL WORDS: {total_words} (target overall ~900-1500)")
    print()

    unused = [c for c in claims if c not in used_claims]
    print("## UNUSED CLAIMS")
    if unused:
        for c in unused:
            print(f"- {c}")
    else:
        print("(all extracted claims appear referenced, or none found)")
    print()

    if short_sections or unused:
        print("## NEXT EXPANSION GUIDANCE (for short or ungrounded sections)")
        print()
        seen = set()
        for mapped, heading, wc, lo, hi in short_sections:
            if mapped in seen:
                continue
            seen.add(mapped)
            sec_claims = [c for c in claims if assign_section(c) in (mapped, "Example or Evidence", "Evidence")]
            print(f"### {mapped} (currently {wc} words, target {lo}–{hi})")
            print(f"Note: {expansion_note(mapped if mapped != 'Evidence / Example' else 'Example or Evidence', mechanism)}")
            print("Guiding questions:")
            for q in expansion_questions(mapped, mechanism, sec_claims):
                print(f"- {q}")
            print()
        if unused and not short_sections:
            print("Consider placing unused claims into matching sections.")
            print(f"Full guidance: python3 tools/script_section_expansion_guide.py {packet}")

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- full expansion questions: python3 tools/script_section_expansion_guide.py {p}")
    print(f"- quality / concrete: python3 tools/quality_scan.py {p} && python3 tools/concrete_gap_filler.py {p}")
    print(f"- after edits: re-run this tool")
    print()
    print("Expand only with sourced detail. Do not invent facts. Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
