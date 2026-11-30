#!/usr/bin/env python3
"""Print a structured script expansion spot-check list.

Parses existing script.md (prefers draft.md if present) in a packet.
Surfaces per-section word bands (hook 20-35, payoff 40-70, body 140-220, CTA 40-80),
total 900-1500, presence of <!-- spoken_words: ... --> comment, and soft flags.
So a human can confirm expansion quality faster than reading raw script or re-running expand_prompt.
Hard gates remain in apply_script.py / quality scanners. Does not invent content, rewrite files, or call YouTube.
Reduces recurring script final / expand review minutes across future videos.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    from phrase_utils import extract_sections, count_spoken_words
except ImportError:
    import re as _re

    def normalize(text: str) -> str:
        return text.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')

    def extract_sections(text: str) -> list[dict[str, str]]:
        sections: list[dict[str, str]] = []
        parts = _re.split(r"^##[ \t]+", text.replace("\r\n", "\n"), flags=_re.M)
        for part in parts[1:]:
            lines = part.splitlines()
            if not lines:
                continue
            title = lines[0].strip()
            body = "\n".join(lines[1:])
            words_m = _re.search(r"^WORDS:\s*\n(.*?)(?=^VISUAL:|^##|\Z)", body, _re.M | _re.S)
            spoken = (words_m.group(1).strip() if words_m else body)
            spoken = _re.sub(r"\s+", " ", spoken).strip()
            sections.append({"title": title, "spoken": normalize(spoken), "need": ""})
        return sections

    def count_spoken_words(text: str) -> int:
        cleaned = _re.sub(r"[^\w\s'-]", " ", normalize(text or ""))
        return len([w for w in cleaned.split() if w.strip()])

# Soft thresholds from prompts/script_expander.md and writer contract
HOOK_BAND = (20, 35)
PAYOFF_BAND = (40, 70)
BODY_BAND = (140, 220)
CTA_BAND = (40, 80)
TOTAL_BAND = (900, 1500)

def classify_section(title: str) -> str:
    t = title.lower().strip()
    if t.startswith("hook"):
        return "hook"
    if "payoff" in t or t.startswith("close") or "ending" in t:
        return "payoff"
    if "cta" in t or "call to action" in t or t.startswith("action"):
        return "cta"
    return "body"

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Print structured script expansion spot-check (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}")
        return 1

    # Prefer draft.md if present (post-writer, pre-apply), else script.md
    path = packet / "draft.md"
    source = "draft.md"
    if not path.is_file():
        path = packet / "script.md"
        source = "script.md"
    if not path.is_file():
        print(f"No draft.md or script.md in {packet}")
        print("Hard gates remain: apply_script.py (dry-run), expand_prompt.py, quality scanners.")
        return 1

    text = path.read_text(encoding="utf-8", errors="replace")
    sections = extract_sections(text)
    if not sections:
        print("SCRIPT_UNPARSEABLE (no ## sections extracted)")
        return 1

    print("SCRIPT EXPAND SPOTCHECK ASSISTANT (structured review list; no invent, no write)")
    print(f"Packet: {packet}")
    print(f"Source: {source}")
    print(f"Sections: {len(sections)}")
    print("Hard gates remain: apply_script.py dry-run, quality_scan.py, originality_report.py.")
    print("Do not invent rewrites; flags are soft hints only.")
    print("=" * 70)
    print()

    # Check for spoken_words comment
    comment_m = re.search(r"<!--\s*spoken_words:\s*(\d+)", text, re.I)
    has_comment = comment_m is not None
    comment_words = int(comment_m.group(1)) if has_comment else None

    total_words = 0
    flags = []
    section_flags = 0
    for i, sec in enumerate(sections, 1):
        title = sec["title"]
        spoken = sec["spoken"]
        wc = count_spoken_words(spoken)
        total_words += wc
        kind = classify_section(title)
        band = {"hook": HOOK_BAND, "payoff": PAYOFF_BAND, "cta": CTA_BAND}.get(kind, BODY_BAND)
        lo, hi = band
        in_band = lo <= wc <= hi
        flag_list = []
        if not spoken.strip():
            flag_list.append("missing_words")
        elif not in_band:
            flag_list.append(f"{kind}_out_of_band")
            section_flags += 1
        flag_str = " [" + ", ".join(flag_list) + "]" if flag_list else ""
        print(f"{i:2d}. {title} ({kind}, {wc} words){flag_str}")
        preview = spoken.split(".")[0][:80] if spoken else "(empty)"
        print(f"     {preview}{'...' if len(spoken) > 80 else ''}")
        print()

    in_total = TOTAL_BAND[0] <= total_words <= TOTAL_BAND[1]
    band_note = "in band" if in_total else f"OUT OF BAND (target {TOTAL_BAND[0]}-{TOTAL_BAND[1]})"
    print(f"Total spoken words: {total_words}  {band_note}")
    if not in_total:
        flags.append("total_out_of_band")
    if not has_comment:
        flags.append("missing_spoken_words_comment")
        print("Spoken-words comment: missing (expected <!-- spoken_words: NNN ... --> at top)")
    else:
        print(f"Spoken-words comment: present (claims {comment_words})")
        if abs(comment_words - total_words) > 20:
            flags.append("comment_word_mismatch")
            print(f"  Note: comment {comment_words} vs counted {total_words} (soft mismatch)")
    if section_flags:
        flags.append(f"sections_out_of_band_{section_flags}")

    print()
    if flags:
        print("Soft flags (human still verifies; do not invent rewrites):")
        for f in flags:
            print(f"  - {f}")
    else:
        print("No soft flags raised (bands and comment look aligned).")
    print()
    print("These flags are soft hints only. Run expand_prompt.py + writer, then apply_script.py --from draft.md for hard path.")
    print("Spot-check time is reduced by scanning this list instead of raw script or full expander rules.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
