#!/usr/bin/env python3
"""Print a focused soft spot-check for the highest-labor script stages.

Combines structure presence (Hook/Payoff/CTA/4-7 beats), total and per-section
word bands, anti-slop hits, spoken-words comment, and a light cadence/repetition
signal into one report. Prefer draft.md then script.md.
Soft informational only. Does not invent content, rewrite files, or call YouTube.
Hard gates remain elsewhere. Reduces recurring human minutes on Script draft +
originality and Script final / expand by replacing several separate scans with
one focused command that compounds across videos.
Now also prints copy-paste recommended next commands based on raised flags.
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
    # Minimal fallback so the tool still runs standalone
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
            sections.append({"title": title, "spoken": normalize(spoken), "need": ""})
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


def classify(title: str) -> str:
    t = title.lower().strip()
    if t.startswith("hook"):
        return "hook"
    if "payoff" in t or t.startswith("close") or "ending" in t or "outcome" in t:
        return "payoff"
    if "cta" in t or "call to action" in t or t.startswith("action") or "assignment" in t:
        return "cta"
    return "beat"


HOOK_BAND = (20, 35)
PAYOFF_BAND = (40, 70)
BODY_BAND = (140, 220)
CTA_BAND = (40, 80)
TOTAL_BAND = (900, 1500)
SHORT_SECTION = 30
LONG_SECTION = 250


def recommended_next(all_flags: list[str], packet: Path) -> list[str]:
    """Map raised soft flags to the smallest useful next commands."""
    p = str(packet)
    recs = []
    flags_set = set(all_flags)
    if any("out_of_band" in f or "beats_out" in f or "missing_" in f or "section_band" in f for f in flags_set):
        recs.append(f"structure/bands: revise sections to match format.md bands then re-run python3 tools/script_focus_spotcheck.py {p}")
        recs.append(f"or use python3 tools/draft_expansion_coach.py {p} / draft_word_progress.py {p}")
    if "missing_spoken_words_comment" in flags_set or any("mismatch" in f for f in flags_set):
        recs.append(f"comment: add or correct <!-- spoken_words: NNN ... --> at top of source then re-run python3 tools/script_focus_spotcheck.py {p}")
    if any("anti_slop" in f for f in flags_set):
        recs.append(f"quality: remove anti-slop phrases (see hits) then re-run python3 tools/script_focus_spotcheck.py {p} or quality_spotcheck_assistant.py {p}")
    if "cadence_or_repetition_hint" in flags_set:
        recs.append(f"cadence: vary sentence length / cut repeated bigrams then re-run python3 tools/script_focus_spotcheck.py {p} or cadence_repetition_scan.py {p}")
    if not recs:
        recs.append(f"aligned: proceed to python3 tools/draft_pre_apply_coach.py {p} for full pre-apply signals, then apply_script.py --write if clear")
    return recs


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Focused soft spot-check for script draft/expand stages (structure + bands + quality; no invent)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}")
        return 1

    path = packet / "draft.md"
    source = "draft.md"
    if not path.is_file():
        path = packet / "script.md"
        source = "script.md"
    if not path.is_file():
        print(f"No draft.md or script.md in {packet}")
        print("Hard gates remain: apply_script.py, format checks in production rules.")
        return 1

    text = path.read_text(encoding="utf-8", errors="replace")
    sections = extract_sections(text)
    if not sections:
        print("SCRIPT_UNPARSEABLE (no ## sections extracted)")
        return 1

    print("SCRIPT FOCUS SPOTCHECK (soft structure + word bands + quality; highest-labor stages)")
    print(f"Packet: {packet}")
    print(f"Source: {source}")
    print(f"Sections: {len(sections)}")
    print("Targets from docs/format.md and expand rules: Hook, Payoff, 4-7 beats, CTA;")
    print("total 900-1500; section bands; anti-slop low. Soft only; no invent, no write.")
    print("Hard gates remain elsewhere. Flags are revision hints.")
    print("=" * 70)
    print()

    kinds = []
    total_words = 0
    section_flags = []
    for i, sec in enumerate(sections, 1):
        kind = classify(sec["title"])
        kinds.append(kind)
        wc = count_spoken_words(sec.get("spoken", ""))
        total_words += wc
        band = {"hook": HOOK_BAND, "payoff": PAYOFF_BAND, "cta": CTA_BAND}.get(kind, BODY_BAND)
        lo, hi = band
        flags = []
        if not sec.get("spoken", "").strip():
            flags.append("missing_words")
        elif not (lo <= wc <= hi):
            flags.append(f"{kind}_out_of_band")
        if wc < SHORT_SECTION and kind != "hook":
            flags.append("short")
        if wc > LONG_SECTION:
            flags.append("long")
        flag_str = " [" + ", ".join(flags) + "]" if flags else ""
        print(f"{i:2d}. {sec['title']} ({kind}, {wc} words){flag_str}")
        if flags:
            section_flags.extend(flags)

    print()
    has_hook = "hook" in kinds
    has_payoff = "payoff" in kinds
    has_cta = "cta" in kinds
    beat_count = kinds.count("beat")

    structure_flags = []
    if not has_hook:
        structure_flags.append("missing_hook")
    if not has_payoff:
        structure_flags.append("missing_payoff")
    if not has_cta:
        structure_flags.append("missing_cta")
    if not (4 <= beat_count <= 7):
        structure_flags.append(f"beats_out_of_range_{beat_count}")

    print(f"Structure: Hook={'yes' if has_hook else 'NO'}  Payoff={'yes' if has_payoff else 'NO'}  "
          f"CTA={'yes' if has_cta else 'NO'}  Beats={beat_count} (target 4-7)")
    in_total = TOTAL_BAND[0] <= total_words <= TOTAL_BAND[1]
    print(f"Total spoken words: {total_words}  {'in band' if in_total else f'OUT OF BAND (target {TOTAL_BAND[0]}-{TOTAL_BAND[1]})'}")

    # Spoken words comment
    comment_m = re.search(r"<!--\s*spoken_words:\s*(\d+)", text, re.I)
    has_comment = comment_m is not None
    comment_words = int(comment_m.group(1)) if has_comment else None
    if not has_comment:
        print("Spoken-words comment: missing (expected <!-- spoken_words: NNN ... -->)")
    else:
        print(f"Spoken-words comment: present (claims {comment_words})")
        if abs(comment_words - total_words) > 20:
            print(f"  soft mismatch vs counted {total_words}")

    # Anti-slop
    body = spoken_words(text)
    pattern_res = compile_word_boundary_patterns(ANTI_SLOP_PATTERNS)
    hits = []
    for phrase, cre in zip(ANTI_SLOP_PATTERNS, pattern_res):
        count = len(list(cre.finditer(body)))
        if count:
            hits.append((phrase, count))
    hits.sort(key=lambda x: -x[1])
    print(f"Anti-slop hits: {len(hits)} distinct ({sum(c for _, c in hits)} total)")
    for phrase, count in hits[:3]:
        print(f"  - {phrase} x{count}")

    # Light cadence / repetition
    sents = [s.strip() for s in re.findall(r"[^.!?]+[.!?]+", body) if s.strip()]
    cadence_note = ""
    if len(sents) >= 5:
        lengths = [len(re.findall(r"\b[\w'-]+\b", s)) for s in sents]
        try:
            mean_len = statistics.mean(lengths)
            stdev = statistics.stdev(lengths) if len(lengths) > 1 else 0.0
            if stdev < 4.0 and len(sents) > 8:
                cadence_note = "low sentence-length variation (possible monotonous cadence)"
        except statistics.StatisticsError:
            mean_len = 0.0
        tokens = re.findall(r"\b[\w'-]+\b", body.lower())
        if len(tokens) > 40:
            bi = [" ".join(tokens[i:i+2]) for i in range(len(tokens)-1)]
            counts = Counter(bi)
            repeats = [p for p, c in counts.items() if c >= 3 and len(p) > 4]
            if repeats:
                cadence_note = (cadence_note + "; " if cadence_note else "") + f"repeated bigrams (e.g. '{repeats[0]}')"
    if cadence_note:
        print(f"Cadence/repetition hint: {cadence_note}")
    else:
        print("Cadence/repetition: no strong soft signals in this pass.")

    print()
    all_flags = structure_flags + (["total_out_of_band"] if not in_total else [])
    if not has_comment:
        all_flags.append("missing_spoken_words_comment")
    if hits:
        all_flags.append(f"anti_slop_hits_{len(hits)}")
    if section_flags:
        all_flags.append("section_band_issues")
    if cadence_note:
        all_flags.append("cadence_or_repetition_hint")

    if all_flags:
        print("Soft flags summary (human still verifies; do not invent rewrites):")
        for f in sorted(set(all_flags)):
            print(f"  - {f}")
    else:
        print("No soft flags raised (structure, bands, and basic quality look aligned).")
    print()
    print("## RECOMMENDED NEXT (flag-specific; copy-paste ready; no invent)")
    for rec in recommended_next(all_flags, packet):
        print(f"- {rec}")
    print()
    print("These flags are soft hints only. Align with docs/format.md and expand rules.")
    print("Spot-check time for the two highest-labor script stages is reduced by this single focused report + actionable next steps.")
    print("Prefer human OAuth step for publish. Hard gates remain in apply_script / quality scanners.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
