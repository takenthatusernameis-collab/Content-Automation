#!/usr/bin/env python3
"""Print a structured format structure spot-check for explainer packets.

Parses existing draft.md or script.md. Identifies Hook, Payoff, body beats, and CTA
per docs/format.md (Hook, Payoff before beat 2, 4–7 beats, CTA).
Surfaces soft flags for missing required segments or beat count outside 4-7.
Does not invent content, rewrite files, or call YouTube. Hard gates remain elsewhere.
Reduces recurring script draft / final review minutes by making structure scan faster.
"""

from __future__ import annotations

import argparse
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


def classify(title: str) -> str:
    t = title.lower().strip()
    if t.startswith("hook"):
        return "hook"
    if "payoff" in t or t.startswith("close") or "ending" in t or "outcome" in t:
        return "payoff"
    if "cta" in t or "call to action" in t or t.startswith("action") or "assignment" in t:
        return "cta"
    return "beat"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Print structured format structure spot-check (Hook/Payoff/beats/CTA; soft only)."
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

    print("FORMAT STRUCTURE SPOTCHECK (soft Hook/Payoff/beats/CTA presence; no invent, no write)")
    print(f"Packet: {packet}")
    print(f"Source: {source}")
    print(f"Sections: {len(sections)}")
    print("Per docs/format.md: Hook, Payoff (before beat 2), 4–7 body beats, CTA.")
    print("Hard gates remain elsewhere. Flags are soft hints only.")
    print("=" * 70)
    print()

    kinds = []
    for i, sec in enumerate(sections, 1):
        kind = classify(sec["title"])
        kinds.append(kind)
        wc = count_spoken_words(sec.get("spoken", ""))
        print(f"{i:2d}. {sec['title']} ({kind}, {wc} words)")

    print()
    has_hook = "hook" in kinds
    has_payoff = "payoff" in kinds
    has_cta = "cta" in kinds
    beat_count = kinds.count("beat")

    flags = []
    if not has_hook:
        flags.append("missing_hook")
    if not has_payoff:
        flags.append("missing_payoff")
    if not has_cta:
        flags.append("missing_cta")
    if not (4 <= beat_count <= 7):
        flags.append(f"beats_out_of_range_{beat_count}")

    print(f"Hook present: {'yes' if has_hook else 'NO'}")
    print(f"Payoff present: {'yes' if has_payoff else 'NO'}")
    print(f"CTA present: {'yes' if has_cta else 'NO'}")
    print(f"Body beats: {beat_count} (target 4–7)")
    print()

    if flags:
        print("Soft flags (human still verifies; do not invent sections):")
        for f in flags:
            print(f"  - {f}")
    else:
        print("No soft flags raised (required segments and beat count look aligned with format).")
    print()
    print("These flags are soft hints only. Align with docs/format.md before final script promotion.")
    print("Spot-check time is reduced by scanning this structure summary instead of raw sections.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
