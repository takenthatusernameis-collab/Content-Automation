#!/usr/bin/env python3
"""Prioritized End-screen-stage action list that aggregates soft signals.

Looks for end_screen_prep.md and script.md. Reports presence, estimated duration,
end-window, CTA signals, and soft flags (missing_prep, short_script, no_cta,
weak_cta, missing_script). Outputs a ranked list of the top 3–5 highest-leverage
next actions with the exact tool command to run.

Soft only: no invented timings, card text, or placements, no writes, no generation,
no API, no secrets. Reduces decision labor on the End-screen stage (1–3 min)
that improves viewer navigation and next-video conversion by collapsing
multiple sequential checks into one prioritized package.
Complements end_screen_one_stop_guide.py.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

WPM = 150
END_SCREEN_SECONDS = 20


def extract_spoken_blocks(text: str) -> list[tuple[str, str]]:
    sections: list[tuple[str, str]] = []
    pattern = re.compile(r"^##\s+(.+?)\s*$", re.M)
    matches = list(pattern.finditer(text))
    for i, m in enumerate(matches):
        header = m.group(1).strip()
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        block = text[start:end]
        wm = re.search(r"WORDS:\s*(.*?)(?:\nVISUAL:|\n##|\Z)", block, re.S | re.I)
        if wm:
            spoken = wm.group(1).strip()
            spoken = re.sub(r"\s+", " ", spoken)
            if spoken:
                sections.append((header, spoken))
    return sections


def format_time(seconds: float) -> str:
    if seconds < 0:
        seconds = 0.0
    total = int(round(seconds))
    m, s = divmod(total, 60)
    return f"{m}:{s:02d}"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prioritized soft action list for the End-screen stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    prep_path = packet / "end_screen_prep.md"
    script_path = packet / "script.md"
    has_prep = prep_path.is_file()
    has_script = script_path.is_file()

    print("END-SCREEN PRIORITY ACTIONS (soft ranked list; no invented timings or cards)")
    print(f"Packet: {packet}")
    print("Aggregates prep/script presence, duration estimates, CTA signals, and soft flags.")
    print("Reduces sequential check + decision labor on the End-screen stage that improves publish package navigation.")
    print("=" * 76)
    print()

    actions: list[tuple[int, str, str]] = []  # (priority, description, tool)

    if not has_script:
        actions.append((100, "script.md missing — cannot estimate end-window or CTA; scaffold or apply script first", "python3 tools/apply_script.py"))
    else:
        if not has_prep:
            actions.append((90, "end_screen_prep.md missing — generate from script WORDS to get window timing", "python3 tools/end_screen_prep.py"))

        # Soft duration / CTA checks when script present
        try:
            text = script_path.read_text(encoding="utf-8", errors="replace")
            blocks = extract_spoken_blocks(text)
            if blocks:
                cumulative = 0.0
                for header, spoken in blocks:
                    wc = len(spoken.split())
                    dur = (wc / WPM) * 60.0
                    cumulative += dur
                if cumulative < END_SCREEN_SECONDS:
                    actions.append((80, f"Estimated duration {format_time(cumulative)} under 20s reserve — review script length or pacing", "python3 tools/end_screen_one_stop_guide.py"))

                cta_spoken = None
                for header, spoken in blocks:
                    if re.search(r"cta|call.to.action|end", header, re.I):
                        cta_spoken = spoken
                        break
                if not cta_spoken and blocks:
                    cta_spoken = blocks[-1][1]
                if not cta_spoken or len(cta_spoken.split()) < 5:
                    actions.append((70, "Weak or missing CTA section near end — strengthen assignment-style call to action", "python3 tools/end_screen_suggest.py"))
                elif re.search(r"\b(subscribe|like|comment|share)\b", cta_spoken, re.I) and not re.search(r"\b(next|watch|try|do|start|open)\b", cta_spoken, re.I):
                    actions.append((60, "CTA looks generic (subscribe/like only) — prefer specific next-action assignment", "python3 tools/end_screen_suggest.py"))
            else:
                actions.append((85, "No WORDS blocks found in script.md — cannot estimate timing", "python3 tools/end_screen_prep.py"))
        except Exception:
            actions.append((50, "Could not parse script for end-screen signals — check script format", "python3 tools/end_screen_one_stop_guide.py"))

    # Always offer scan if publish.md likely exists or for quality
    if has_script or has_prep:
        actions.append((40, "Scan for weak/generic CTA language in publish.md or script", "python3 tools/end_screen_scan.py"))
        actions.append((30, "Check consistency between CTA text and end-screen elements", "python3 tools/cta_end_screen_consistency.py"))

    if not any(a[0] >= 50 for a in actions):
        actions.append((20, "Technical signals clear; focus on human sensory review of CTA clarity and placement", "python3 tools/end_screen_one_stop_guide.py"))
        actions.append((10, "Confirm human approval of end-screen package then proceed to publish path", "python3 tools/end_screen_one_stop_guide.py"))

    # Sort by priority descending, take top 5
    actions.sort(key=lambda x: -x[0])
    top = actions[:5]

    print("## TOP PRIORITY ACTIONS (highest leverage first)")
    if not top:
        print("- No major soft flags. Focus on human confirmation of CTA quality and window timing.")
        print(f"  next: python3 tools/end_screen_one_stop_guide.py {packet}")
    else:
        for i, (_, desc_text, tool) in enumerate(top, 1):
            print(f"{i}. {desc_text}")
            print(f"   next: {tool} {packet}")
    print()

    print("## RECOMMENDED FULL PATH")
    print(f"- one-stop starter: python3 tools/end_screen_one_stop_guide.py {packet}")
    print(f"- prep: python3 tools/end_screen_prep.py {packet}")
    print(f"- scan: python3 tools/end_screen_scan.py {packet}")
    print(f"- suggest: python3 tools/end_screen_suggest.py {packet}")
    print()
    print("Soft only. Do not invent timings or card text. Primary remaining human gate remains OAuth secrets while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
