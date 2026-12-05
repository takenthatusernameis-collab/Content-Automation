#!/usr/bin/env python3
"""Advise on highest-impact actions for top recurring labor stages.

Dynamically parses docs/labor_reduction_map.md (excludes one-time OAuth) for current top stages.
If a packet is given, runs lightweight checks on script.md or draft.md and surfaces concrete soft flags
so agents and humans can target compounding reductions in the highest-minute stages without credentials.
Now also prints copy-paste recommended next commands based on raised flag keys.
Soft informational only. Does not invent content, rewrite files, or call YouTube.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

try:
    from phrase_utils import extract_sections, count_spoken_words, spoken_words
except ImportError:
    print("phrase_utils not available; falling back to basic parse", file=sys.stderr)
    extract_sections = None  # type: ignore

MAP = ROOT / "docs" / "labor_reduction_map.md"
ROW_RE = re.compile(
    r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|",
    re.M,
)

TARGET_TOTAL = (900, 1500)
HOOK_BAND = (20, 35)
SHORT_SECTION = 30
LONG_SECTION = 250


def parse_minutes(text: str) -> float:
    """Return midpoint of a range like '6–18' or '0–5' or single number."""
    text = text.strip()
    if not text or text.startswith("**"):
        return 0.0
    nums = re.findall(r"(\d+(?:\.\d+)?)", text.replace("–", "-"))
    if not nums:
        return 0.0
    if len(nums) == 1:
        return float(nums[0])
    return (float(nums[0]) + float(nums[-1])) / 2


def get_top_recurring_stages(n: int = 3) -> list[tuple[float, str, str]]:
    """Parse labor map, exclude OAuth, return top n by midpoint."""
    if not MAP.is_file():
        return []
    text = MAP.read_text(encoding="utf-8")
    stages = []
    for m in ROW_RE.finditer(text):
        stage, mins, state, notes = m.groups()
        stage = stage.strip()
        if stage.lower() in ("stage", "---") or not stage or stage.startswith("**"):
            continue
        if "oauth" in stage.lower():
            continue
        mid = parse_minutes(mins)
        if mid > 0:
            stages.append((mid, stage, mins.strip()))
    stages.sort(reverse=True)
    return stages[:n]


def analyze_script(packet: Path) -> tuple[list[str], list[str]]:
    """Return (soft-flag suggestions, raw flag keys) for script stages."""
    suggestions: list[str] = []
    flag_keys: list[str] = []
    # Prefer draft.md (pre-apply) then script.md
    source = packet / "draft.md"
    if not source.is_file():
        source = packet / "script.md"
    if not source.is_file():
        suggestions.append("No draft.md or script.md found. Use draft_starter.py then expand, or apply_script.py.")
        flag_keys.append("no_script")
        return suggestions, flag_keys

    text = source.read_text(encoding="utf-8", errors="replace")
    if extract_sections is None:
        suggestions.append("Could not parse sections; check format or ensure phrase_utils is importable.")
        flag_keys.append("parse_error")
        return suggestions, flag_keys

    sections = extract_sections(text)
    if not sections:
        suggestions.append("SCRIPT_UNPARSEABLE: no ## sections. Check format against production rules.")
        flag_keys.append("unparseable")
        return suggestions, flag_keys

    total = 0
    hook_ok = False
    short_count = 0
    long_count = 0
    for sec in sections:
        wc = count_spoken_words(sec.get("spoken", ""))
        total += wc
        title = sec.get("title", "").lower()
        if title.startswith("hook"):
            if HOOK_BAND[0] <= wc <= HOOK_BAND[1]:
                hook_ok = True
            else:
                suggestions.append(f"Hook section '{sec['title']}' is {wc} words (target {HOOK_BAND[0]}-{HOOK_BAND[1]}). Tighten or expand for better retention.")
                flag_keys.append("hook_out_of_band")
        if wc < SHORT_SECTION and not title.startswith("hook"):
            short_count += 1
        if wc > LONG_SECTION:
            long_count += 1

    if not (TARGET_TOTAL[0] <= total <= TARGET_TOTAL[1]):
        suggestions.append(f"Total spoken words {total} outside target {TARGET_TOTAL[0]}-{TARGET_TOTAL[1]}. Adjust section lengths or use script_expander / draft_expansion_coach.py.")
        flag_keys.append("total_out_of_band")
    if short_count > 2:
        suggestions.append(f"{short_count} sections are very short (<{SHORT_SECTION} words). Expand key ideas for better pacing (see draft_expansion_coach.py).")
        flag_keys.append("many_short_sections")
    if long_count > 1:
        suggestions.append(f"{long_count} sections are long (>{LONG_SECTION} words). Split or tighten for readability/cadence.")
        flag_keys.append("many_long_sections")
    if not any(s.get("title", "").lower().startswith("hook") for s in sections):
        suggestions.append("No clear Hook section detected. Add or label one for stronger open.")
        flag_keys.append("missing_hook")

    # Simple repetition hint
    words = spoken_words(text).lower().split()
    if len(words) > 50:
        from collections import Counter
        bi = [" ".join(words[i:i+2]) for i in range(len(words)-1)]
        counts = Counter(bi)
        repeats = [p for p, c in counts.items() if c >= 4 and len(p) > 5]
        if repeats:
            suggestions.append(f"Possible repeated bigrams (e.g. '{repeats[0]}'). Run tools/cadence_repetition_scan.py for full signals.")
            flag_keys.append("repetition_hint")

    if not suggestions:
        suggestions.append(f"Script in {source.name} looks within soft bands. Run quality_spotcheck_assistant.py and script_expand_spotcheck_assistant.py for deeper review.")
        flag_keys.append("aligned")
    return suggestions, flag_keys


def recommended_next(flag_keys: list[str], packet: Path) -> list[str]:
    """Map raised soft flag keys to the smallest useful next commands."""
    p = str(packet)
    recs = []
    keys = set(flag_keys)
    if "no_script" in keys:
        recs.append(f"start: python3 tools/draft_starter.py {p} then expand into draft.md")
    if "unparseable" in keys or "parse_error" in keys:
        recs.append(f"format: fix ## section headings to match format.md then re-run this tool or python3 tools/script_focus_spotcheck.py {p}")
    if any(k in keys for k in ("hook_out_of_band", "total_out_of_band", "many_short_sections", "many_long_sections", "missing_hook")):
        recs.append(f"structure/bands: revise sections to match format.md bands then re-run python3 tools/script_focus_spotcheck.py {p} or this advisor")
        recs.append(f"or use python3 tools/draft_expansion_coach.py {p} / draft_word_progress.py {p}")
    if "repetition_hint" in keys:
        recs.append(f"cadence: vary sentence length / cut repeated bigrams then re-run python3 tools/cadence_repetition_scan.py {p} or script_focus_spotcheck.py {p}")
    if "aligned" in keys or not recs:
        recs.append(f"aligned: proceed to python3 tools/draft_pre_apply_coach.py {p} for full pre-apply signals, then apply_script.py --write if clear")
    # Always suggest the focused checker as a follow-up
    if "script_focus" not in str(recs):
        recs.append(f"focused review: python3 tools/script_focus_spotcheck.py {p}")
    return recs


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Advise on top recurring labor stages with packet-specific soft flags. Soft only."
    )
    parser.add_argument("packet", nargs="?", type=Path, help="Optional packet folder to analyze")
    args = parser.parse_args()

    print("TOP LABOR ACTION ADVISOR (dynamic top stages + soft flags; no invent, no write)")
    print("Primary remaining gate is still the human OAuth step (one-time, ~10-20 min).")
    print("Prefer reductions in the highest recurring stages that compound across many videos.")
    print()

    top = get_top_recurring_stages(3)
    if top:
        print("Top recurring stages (from labor_reduction_map.md, OAuth excluded):")
        for i, (mid, stage, mins) in enumerate(top, 1):
            print(f"  {i}. {stage} ({mins}, midpoint ~{mid:.1f})")
            if "script" in stage.lower():
                print("     -> Use draft_starter.py / draft_pre_apply_coach.py / script_*_spotcheck_assistant.py")
            elif "narration" in stage.lower():
                print("     -> vo_spotcheck_assistant.py (Q1 uses generated take)")
            else:
                print("     -> See corresponding *_spotcheck_assistant.py")
        print()
    else:
        print("Could not parse labor map; falling back to known high stages.")
        print()

    if args.packet:
        packet = args.packet.resolve()
        if not packet.is_dir():
            print(f"Not a directory: {packet}")
            return 1
        print(f"Analyzing packet: {packet}")
        print("-" * 60)
        flags, flag_keys = analyze_script(packet)
        for i, s in enumerate(flags, 1):
            print(f"{i}. {s}")
        print()
        print("## RECOMMENDED NEXT (flag-specific; copy-paste ready; no invent)")
        for rec in recommended_next(flag_keys, packet):
            print(f"- {rec}")
        print()
        print("Suggested additional review commands (prefer the ones matching top stages):")
        print(f"  python3 tools/draft_pre_apply_coach.py {packet}")
        print(f"  python3 tools/script_spotcheck_assistant.py {packet}")
        print(f"  python3 tools/script_expand_spotcheck_assistant.py {packet}")
        print(f"  python3 tools/cadence_repetition_scan.py {packet}")
        print(f"  python3 tools/quality_spotcheck_assistant.py {packet}")
    else:
        print("No packet given. Provide one to get packet-specific soft flags.")
        print("Example: python3 tools/top_labor_action_advisor.py videos/sample-001-why-systems-beat-motivation")

    print()
    print("These suggestions reduce review minutes; human still verifies. Hard gates remain elsewhere.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
