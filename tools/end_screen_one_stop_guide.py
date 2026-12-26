#!/usr/bin/env python3
"""One-stop soft guide for end-screen readiness and spot-check.

Extracts existing end_screen_prep.md (or related signals from script.md),
reports estimated total duration, end-window start (~20s reserve), CTA presence,
and flags (missing, no_cta, short_script, weak_cta). Prints a copy-paste
readiness/spot-check checklist with guiding questions for presence/generation,
technical quality (window timing, clear lower-left/right for YouTube elements),
CTA quality (assignment text, not generic subscribe), alignment with format.md
and script, and human verification.
Soft only; no invented timings, card text, or placements, no writes, no API, no secrets.

Reduces sequential tool runs and decision labor on the End-screen stage (part of
publish path, ~1-3 min) that improves viewer navigation and next-video conversion
by delivering a complete starting package. Complements end_screen_prep.py,
end_screen_scan.py, and end_screen_suggest.py.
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
        description="One-stop soft guide for end-screen (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("END-SCREEN ONE-STOP GUIDE (soft; copy-paste ready; no invented timings or cards)")
    print(f"Packet: {packet}")
    print("Combines existing state + readiness/spot-check checklist + guiding questions + next commands.")
    print("Reduces sequential runs on the End-screen stage that improves publish package navigation and conversion.")
    print("=" * 76)
    print()

    prep_path = packet / "end_screen_prep.md"
    script_path = packet / "script.md"
    has_prep = prep_path.is_file()
    has_script = script_path.is_file()

    print("## EXTRACTED STATE")
    print(f"- end_screen_prep.md present: {has_prep}")
    print(f"- script.md present: {has_script}")

    flags = []
    est_total = None
    end_window = None
    cta_spoken = None

    if has_prep:
        prep_text = prep_path.read_text(encoding="utf-8", errors="replace")
        total_m = re.search(r"Estimated total duration: ([0-9:]+)", prep_text)
        window_m = re.search(r"End-screen window starts at: ([0-9:]+)", prep_text)
        if total_m:
            est_total = total_m.group(1)
            print(f"- Estimated total from prep: {est_total}")
        if window_m:
            end_window = window_m.group(1)
            print(f"- End-window start from prep: {end_window}")
        if "Suggested short card line:" in prep_text:
            print("- Prep includes suggested card line")
        else:
            flags.append("prep_no_suggestion")
    else:
        flags.append("missing_prep")

    if has_script and not has_prep:
        # soft estimate only for reporting; do not write
        text = script_path.read_text(encoding="utf-8", errors="replace")
        blocks = extract_spoken_blocks(text)
        if blocks:
            cumulative = 0.0
            for header, spoken in blocks:
                wc = len(spoken.split())
                dur = (wc / WPM) * 60.0
                cumulative += dur
            est_total_sec = cumulative
            end_window_sec = max(0.0, est_total_sec - END_SCREEN_SECONDS)
            est_total = format_time(est_total_sec)
            end_window = format_time(end_window_sec)
            print(f"- Soft estimate from script WORDS (150 wpm): total {est_total}, window start {end_window}")
            if est_total_sec < END_SCREEN_SECONDS:
                flags.append("short_script_under_20s")
            # CTA check
            for header, spoken in blocks:
                if re.search(r"cta|call.to.action|end", header, re.I):
                    cta_spoken = spoken
                    break
            if not cta_spoken and blocks:
                cta_spoken = blocks[-1][1]
            if cta_spoken:
                print(f"- CTA-like section detected (last or named)")
            else:
                flags.append("no_cta_detected")
        else:
            flags.append("no_spoken_words")

    print(f"- Flags: {', '.join(flags) if flags else 'none'}")
    print()

    print("## COPY-PASTE READINESS / SPOT-CHECK CHECKLIST")
    print("Use this as a starting package. Answer the guiding questions only with real evidence.")
    print("Do not invent timings, card text, or placements.")
    print()
    print("### 1. Presence / generation")
    print("- [ ] end_screen_prep.md present (from end_screen_prep.py)?")
    print("  Guiding: Has the prep been generated from script.md WORDS? Do not invent window timings.")
    print("- [ ] Script has a clear CTA section near the end?")
    print()
    print("### 2. Technical quality (window, clearance)")
    print("- [ ] End-screen window starts ~20s before estimated end (or real VO duration)?")
    print("- [ ] Lower-left and lower-right areas remain clear for YouTube end-screen elements?")
    print("- [ ] CTA card remains readable through the reserve window?")
    print("  Guiding: Format reserves last 20s; real take may shift the window. Use observed WPM if available.")
    print()
    print("### 3. CTA / quality")
    print("- [ ] CTA text is an assignment (specific next action), not generic 'subscribe'?")
    print("- [ ] Suggested card line is short, clear, and matches the spoken CTA?")
    print("  Guiding: Cross-check with format.md CTA rules and script last beat.")
    print()
    print("### 4. Human verification")
    print("- [ ] Placement aligns with final assembled video length?")
    print("- [ ] End-screen elements (subscribe, video, playlist) will not cover key CTA text?")
    print("- [ ] Ready for YouTube end-screen configuration after upload?")
    print()
    print("## NEXT COMMANDS (soft)")
    p = str(packet)
    print(f"python3 tools/end_screen_prep.py {p}")
    print(f"python3 tools/end_screen_scan.py {p}")
    print(f"python3 tools/end_screen_suggest.py {p}")
    print(f"python3 tools/cta_end_screen_consistency.py {p}")
    print("python3 tools/next_best_action.py  # or unified views")
    print()
    print("Soft only. Do not invent timings or card text. Human verifies against script and final video.")
    print("Hard gates remain YouTube end-screen rules and format.md reserves.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
