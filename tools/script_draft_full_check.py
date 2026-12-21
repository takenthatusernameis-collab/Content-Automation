#!/usr/bin/env python3
"""Soft combined draft progress + concrete + unused claims checker.

Reads draft.md, idea.md, research.md/sources.md.
Parses ## sections and WORDS content, counts words vs soft targets,
flags short/long sections, detects simple concrete elements (numbers, % , locations-ish),
lists unused claims, and for short or low-concrete sections prints guiding notes.
Soft only; no invented prose, no writes, no secrets.
Reduces mid-draft multi-tool checking labor on the highest recurring script stage
by delivering one combined report with progress, concreteness, and next actions.
Complements script_draft_progress_checker.py and script_concrete_elements_scan.py.
"""

from __future__ import annotations

import argparse
import re
import sys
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

CONCRETE_PATTERNS = [
    r"\b\d+[%]?\b",
    r"\b\d{4}\b",
    r"\$\d+",
    r"\b(city|cities|location|place|country|state|km|miles|percent)\b",
]

def extract_field(text: str, field: str) -> str:
    if not text:
        return ""
    m = re.search(rf"^(?:-\s*)?{re.escape(field)}\s*[:|-]\s*(.+)$", text, re.MULTILINE | re.IGNORECASE)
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

def parse_draft_sections(text: str) -> list[tuple[str, str]]:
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
        elif in_words and line.strip() and not line.startswith("VISUAL:"):
            current_words.append(line.strip())
        elif line.strip().startswith("VISUAL:"):
            in_words = False
    if current_heading is not None:
        sections.append((current_heading, " ".join(current_words).strip()))
    return sections

def map_heading(heading: str) -> str:
    h = heading.lower()
    for key, val in HEADING_MAP.items():
        if key in h:
            return val
    return heading

def word_count(text: str) -> int:
    return len(re.findall(r"\b\w+\b", text))

def concrete_score(text: str) -> int:
    score = 0
    for pat in CONCRETE_PATTERNS:
        score += len(re.findall(pat, text, re.IGNORECASE))
    return score

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft combined draft progress + concrete + unused claims checker (no invented prose)"
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("SCRIPT DRAFT FULL CHECK (soft; progress + concrete + unused claims; no invented prose)")
    print(f"Packet: {packet}")
    print("Combines word progress vs targets, simple concrete-element flags, unused claims, and next actions.")
    print("Complements progress_checker and concrete_elements_scan. Use mid-draft to prioritize expansion.")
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
        print("No draft.md found.")
        print(f"Recommended: python3 tools/script_guided_draft_skeleton.py {packet}")
        return 0

    draft_text = draft.read_text(encoding="utf-8", errors="replace")
    sections = parse_draft_sections(draft_text)

    if not sections:
        print("No ## sections with WORDS: found.")
        return 0

    print("## DRAFT SECTION FULL CHECK")
    print()
    total_words = 0
    used_claims = set()
    issues = []

    for heading, words in sections:
        mapped = map_heading(heading)
        wc = word_count(words)
        total_words += wc
        conc = concrete_score(words)
        lo, hi = TARGETS.get(mapped, (0, 0))
        status = "ok"
        if lo > 0:
            if wc < lo:
                status = "SHORT"
                issues.append(f"{mapped}: short ({wc} < {lo})")
            elif wc > hi * 1.2:
                status = "LONG"
        if conc == 0 and wc > 50:
            status += " + LOW-CONCRETE"
            issues.append(f"{mapped}: low concrete (score 0)")
        for c in claims:
            if c.lower()[:20] in words.lower():
                used_claims.add(c)
        print(f"### {heading} → {mapped}")
        print(f"Words: {wc}  Target: {lo}–{hi}  Concrete score: {conc}  Status: {status}")
        if words:
            preview = words[:60].replace("\n", " ") + ("..." if len(words) > 60 else "")
            print(f"Preview: {preview}")
        print()

    print(f"## TOTAL WORDS: {total_words}")
    print()

    unused = [c for c in claims if c not in used_claims]
    print("## UNUSED CLAIMS")
    if unused:
        for c in unused:
            print(f"- {c}")
    else:
        print("(none detected)")
    print()

    if issues:
        print("## ISSUES TO ADDRESS")
        for i in issues:
            print(f"- {i}")
        print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- detailed progress: python3 tools/script_draft_progress_checker.py {p}")
    print(f"- expansion guide: python3 tools/script_section_expansion_guide.py {p}")
    print(f"- concrete scan: python3 tools/script_concrete_elements_scan.py {p}")
    print("- re-run this after edits")
    print()
    print("Expand only with sourced detail. Do not invent facts. Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
