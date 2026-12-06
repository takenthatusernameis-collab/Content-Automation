#!/usr/bin/env python3
"""Print a prioritized action plan for the two highest-labor script stages.

Combines precise midpoint deltas from word_bands, structure presence,
anti-slop hits, and cadence hints into one soft report with copy-paste
next commands. Prefers draft.md then script.md. Does not invent content,
rewrite files, or call YouTube. Soft informational only.

Reduces recurring human minutes on Script draft + originality and Script
final / expand by replacing several separate tool runs with one focused
prioritized plan that compounds across every future packet.
"""

from __future__ import annotations

import argparse
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

try:
    from phrase_utils import (
        extract_sections,
        count_spoken_words,
        spoken_words,
        ANTI_SLOP_PATTERNS,
        compile_word_boundary_patterns,
    )
except ImportError:
    def normalize(text: str) -> str:
        return text.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')

    def extract_sections(text: str) -> list[dict[str, str]]:
        sections: list[dict[str, str]] = []
        parts = re.split(r"^##[ \t]+", text.replace("\r\n", "\n"), flags=re.M)
        for part in parts[1:]:
            lines = part.splitlines()
            if not lines:
                continue
            title = lines[0].strip()
            body = "\n".join(lines[1:])
            words_m = re.search(r"^WORDS:\s*\n(.*?)(?=^VISUAL:|^##|\Z)", body, re.M | re.S)
            spoken = (words_m.group(1).strip() if words_m else body)
            spoken = re.sub(r"\s+", " ", spoken).strip()
            sections.append({"title": title, "spoken": normalize(spoken)})
        return sections

    def count_spoken_words(text: str) -> int:
        cleaned = re.sub(r"[^\w\s'-]", " ", normalize(text or ""))
        return len([w for w in cleaned.split() if w.strip()])

    def spoken_words(text: str) -> str:
        return text

    ANTI_SLOP_PATTERNS = (
        "in today's fast-paced world", "let's dive in", "game changer", "unlock your potential",
        "the key is", "in conclusion", "to summarize",
    )

    def compile_word_boundary_patterns(phrases):
        return tuple(re.compile(r"\b" + re.escape(p) + r"\b", re.I) for p in phrases)

from word_bands import TARGETS, classify, midpoint


try:
    from idea_utils import extract as extract_idea
except ImportError:
    def extract_idea(text: str):
        return "", "", ""

def checklist_for(heading: str, mech: str) -> list[str]:
    """Mechanism-grounded expansion elements for a SHORT beat. No invented lines."""
    base = (mech or "the written default")[:50]
    h = heading.lower()
    if "install" in h or "beat 1" in h:
        return [
            f"One worked example of writing the {base} at the top of the open list before scrolling.",
            "A distinction between reopening the whole page vs. finishing the first two minutes.",
            "The exact file or note location the viewer already has.",
        ]
    if "place" in h or "cue" in h or "beat 2" in h:
        return [
            f"Where the written {base} lives so the reopen ends (sticky, note app, top of document).",
            "A short scene of the stall starting when the cue is missing.",
            "One physical or file action the viewer can finish in under two minutes.",
        ]
    if "test" in h or "beat 3" in h:
        return [
            f"An operational check the viewer can run the same day using the {base}.",
            "What success looks like (the stall does not reopen).",
            "A failure signal if the test is skipped.",
        ]
    if "failure" in h or "beat 4" in h:
        return [
            f"What repeats when the {base} is absent: the list stays the whole page, the next action stays unnamed.",
            "A concrete scene of the delay starting again.",
            "The missing cue that would have ended the reopen.",
        ]
    if "keep" in h or "beat 5" in h:
        return [
            f"How the constraint of the {base} stays after the first install (not pep).",
            "One way the cue remains visible on the device or in the file the viewer already uses.",
            "What changes if the default is removed.",
        ]
    return [
        f"One concrete worked example of the {base} on this packet's stall.",
        "A distinction or operational test the viewer can run the same day.",
        "A short failure-mode scene when the mechanism is absent.",
    ]

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prioritized soft action plan for highest-labor script stages (deltas + structure + quality; no invent)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    path = packet / "draft.md"
    source = "draft.md"
    if not path.is_file():
        path = packet / "script.md"
        source = "script.md"
    if not path.is_file():
        print(f"No draft.md or script.md in {packet}")
        return 1

    text = path.read_text(encoding="utf-8", errors="replace")
    sections = extract_sections(text)
    if not sections:
        print("SCRIPT_UNPARSEABLE (no ## sections)")
        return 1

    print("SCRIPT LABOR ACTION PLAN (soft prioritized deltas + structure + quality; highest-labor stages)")
    print(f"Packet: {packet}")
    print(f"Source: {source}")
    print("Targets from docs/format.md via word_bands.py: Hook 20-35, Payoff 40-70, Beats 140-220, CTA 40-80, total 900-1500.")
    print("Soft only; no invent, no write. Add concrete examples/distinctions/failure modes. Hard gates elsewhere.")
    print("=" * 76)
    print()

    total = 0
    plans = []
    kinds = []
    for sec in sections:
        kind = classify(sec["title"])
        kinds.append(kind)
        wc = count_spoken_words(sec.get("spoken", ""))
        total += wc
        band = TARGETS.get(kind, TARGETS["beat"])
        mid = midpoint(band)
        delta = mid - wc
        status = "OK" if band[0] <= wc <= band[1] else ("SHORT" if wc < band[0] else "LONG")
        plans.append((sec["title"], kind, wc, mid, delta, status, band))

    print(f"{'Section':<42} {'Words':>6} {'Mid':>5} {'Delta':>6} {'Status':<6}")
    print("-" * 76)
    for heading, kind, wc, mid, delta, status, band in plans:
        print(f"{heading[:40]:<42} {wc:>6} {mid:>5} {delta:>+6} {status:<6}")

    total_mid = midpoint(TARGETS["total"])
    total_delta = total_mid - total
    total_status = "OK" if TARGETS["total"][0] <= total <= TARGETS["total"][1] else ("SHORT" if total < TARGETS["total"][0] else "LONG")
    print("-" * 76)
    print(f"{'TOTAL':<42} {total:>6} {total_mid:>5} {total_delta:>+6} {total_status:<6}")
    print()

    # Rough expansion effort estimate (soft; 20 words/min with checklists)
    short_words = sum(max(0, p[4]) for p in plans if p[5] == "SHORT")
    total_short = max(0, total_delta)
    est_min = round((short_words + total_short) / 20.0)
    print(f"Estimated expansion effort (soft heuristic, ~20 wpm guided): ~{est_min} minutes for short sections + total.")
    print("(Reduces free-form time; actual varies. Prefer concrete checklist elements.)")
    print()

    # Structure
    has_hook = "hook" in kinds
    has_payoff = "payoff" in kinds
    has_cta = "cta" in kinds
    beat_count = kinds.count("beat")
    print(f"Structure: Hook={'yes' if has_hook else 'NO'}  Payoff={'yes' if has_payoff else 'NO'}  "
          f"CTA={'yes' if has_cta else 'NO'}  Beats={beat_count} (target 4-7)")

    # Anti-slop + cadence (light)
    body = spoken_words(text)
    pattern_res = compile_word_boundary_patterns(ANTI_SLOP_PATTERNS)
    hits = [(phrase, len(list(cre.finditer(body)))) for phrase, cre in zip(ANTI_SLOP_PATTERNS, pattern_res)]
    hits = [(p, c) for p, c in hits if c]
    hits.sort(key=lambda x: -x[1])
    print(f"Anti-slop hits: {len(hits)} distinct ({sum(c for _, c in hits)} total)")
    for phrase, count in hits[:2]:
        print(f"  - {phrase} x{count}")

    sents = [s.strip() for s in re.findall(r"[^.!?]+[.!?]+", body) if s.strip()]
    cadence_note = ""
    if len(sents) >= 5:
        lengths = [len(re.findall(r"\b[\w'-]+\b", s)) for s in sents]
        try:
            if len(lengths) > 1 and statistics.stdev(lengths) < 4.0 and len(sents) > 8:
                cadence_note = "low sentence-length variation"
        except statistics.StatisticsError:
            pass
        tokens = re.findall(r"\b[\w'-]+\b", body.lower())
        if len(tokens) > 40:
            bi = [" ".join(tokens[i:i+2]) for i in range(len(tokens)-1)]
            repeats = [p for p, c in Counter(bi).items() if c >= 3 and len(p) > 4]
            if repeats:
                cadence_note = (cadence_note + "; " if cadence_note else "") + f"repeated bigrams (e.g. '{repeats[0]}')"
    if cadence_note:
        print(f"Cadence hint: {cadence_note}")
    else:
        print("Cadence: no strong soft signals.")
    print()

    # Prioritized actions
    # Load mechanism for grounded checklists (soft only)
    mech = "the written default"
    idea_path = packet / "idea.md"
    if idea_path.is_file():
        try:
            mech, _p, _t = extract_idea(idea_path.read_text(encoding="utf-8", errors="replace"))
            mech = mech or "the written default"
        except Exception:
            pass

    print(f"Mechanism used for checklists: {mech[:80]}{'...' if len(mech)>80 else ''}")
    print()
    print("## PRIORITIZED ACTIONS (largest deltas first; soft only)")
    shorts = [p for p in plans if p[5] == "SHORT"]
    if shorts or total_status != "OK":
        for heading, kind, wc, mid, delta, status, band in sorted(shorts, key=lambda x: -abs(x[4]))[:6]:
            print(f"- Expand '{heading.strip()}': add ~{max(0, delta)} words (to midpoint {mid}; band {band[0]}-{band[1]})")
            if kind == "beat" and status == "SHORT":
                print("  Suggested elements (no invented lines):")
                for item in checklist_for(heading, mech):
                    print(f"    * {item}")
        if total_status != "OK":
            print(f"- Overall total: add ~{max(0, total_delta)} words to reach midpoint {total_mid}")
    else:
        print("- Sections and total within bands. Focus on quality and concrete examples.")

    if not has_hook or not has_payoff or not has_cta or not (4 <= beat_count <= 7):
        print("- Fix structure: ensure Hook, Payoff, 4-7 Beats, CTA present.")

    if hits:
        print(f"- Remove anti-slop phrases ({len(hits)} distinct hits).")
    if cadence_note:
        print("- Vary sentence length / reduce repeated bigrams.")

    print()
    print("## RECOMMENDED NEXT (copy-paste ready)")
    p = str(packet)
    print(f"- detailed deltas: python3 tools/draft_expansion_planner.py {p}")
    print(f"- per-beat checklist: python3 tools/draft_beat_expansion_starter.py {p}")
    print(f"- focused spotcheck: python3 tools/script_focus_spotcheck.py {p}")
    print(f"- coach/progress: python3 tools/draft_expansion_coach.py {p}")
    if not hits and not cadence_note and total_status == "OK":
        print(f"- pre-apply: python3 tools/draft_pre_apply_coach.py {p}")
    print()
    print("These targets reduce free-form padding time. Prefer concrete actions over slogans.")
    print("Prefer the human OAuth step for publish once local gates pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
