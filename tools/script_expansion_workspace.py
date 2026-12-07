#!/usr/bin/env python3
"""Print a single consolidated soft expansion workspace for script stages.

Shows current spoken-word status vs bands, prioritized short deltas, structure
flags, and mechanism-grounded checklist items for SHORT beats in one view.
Prefers draft.md then script.md. Does not invent spoken lines, rewrite files,
or call YouTube. Soft informational only.

Reduces recurring human minutes on Script draft + originality and Script final
/ expand by collapsing planner + checklist + status into one focused output
that compounds across every future packet.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    from phrase_utils import extract_sections, count_spoken_words, spoken_words
except ImportError:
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
            sections.append({"title": title, "spoken": spoken})
        return sections

    def count_spoken_words(text: str) -> int:
        cleaned = re.sub(r"[^\w\s'-]", " ", text or "")
        return len([w for w in cleaned.split() if w.strip()])

    def spoken_words(text: str) -> str:
        return text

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
        description="Consolidated soft expansion workspace for highest-labor script stages (status + deltas + checklists; no invent)."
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

    print("SCRIPT EXPANSION WORKSPACE (soft consolidated status + short targets + grounded checklists)")
    print(f"Packet: {packet}")
    print(f"Source: {source}")
    print("Targets via word_bands.py: Hook 20-35, Payoff 40-70, Beats 140-220, CTA 40-80, total 900-1500.")
    print("Soft only; no invent, no write. Fill concrete examples/distinctions/failure modes from the lists below.")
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

    has_hook = "hook" in kinds
    has_payoff = "payoff" in kinds
    has_cta = "cta" in kinds
    beat_count = kinds.count("beat")
    print(f"Structure: Hook={'yes' if has_hook else 'NO'}  Payoff={'yes' if has_payoff else 'NO'}  "
          f"CTA={'yes' if has_cta else 'NO'}  Beats={beat_count} (target 4-7)")
    print()

    # Mechanism for checklists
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

    shorts = [p for p in plans if p[5] == "SHORT"]
    if shorts or total_status != "OK":
        print("## SHORT TARGETS + GROUNDED CHECKLISTS (largest deltas first)")
        for heading, kind, wc, mid, delta, status, band in sorted(shorts, key=lambda x: -abs(x[4]))[:6]:
            print(f"### {heading.strip()}")
            print(f"- Current: {wc} words | Target midpoint: {mid} (band {band[0]}-{band[1]}) | Add ~{max(0, delta)} words")
            if kind == "beat" and status == "SHORT":
                print("- Suggested elements to add (no invented lines):")
                for item in checklist_for(heading, mech):
                    print(f"  * {item}")
            print()
        if total_status != "OK":
            print(f"### TOTAL")
            print(f"- Current: {total} words | Target midpoint: {total_mid} | Add ~{max(0, total_delta)} words")
            print()
    else:
        print("## ALL SECTIONS WITHIN BANDS")
        print("Focus on quality, concrete examples, and anti-slop removal. No large expansion needed.")
        print()

    if not has_hook or not has_payoff or not has_cta or not (4 <= beat_count <= 7):
        print("## STRUCTURE NOTE")
        print("- Ensure Hook, Payoff, 4-7 Beats, and CTA are present.")
        print()

    print("## RECOMMENDED NEXT (copy-paste ready)")
    p = str(packet)
    print(f"- full action plan: python3 tools/script_labor_action_plan.py {p}")
    print(f"- per-beat checklist only: python3 tools/draft_beat_expansion_starter.py {p}")
    print(f"- detailed deltas: python3 tools/draft_expansion_planner.py {p}")
    print(f"- focused spotcheck: python3 tools/script_focus_spotcheck.py {p}")
    print()
    print("These targets reduce free-form padding time. Prefer concrete actions over slogans.")
    print("Prefer the human OAuth step for publish once local gates pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
