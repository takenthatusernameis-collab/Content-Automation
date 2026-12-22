#!/usr/bin/env python3
"""Soft combined captions check: extraction, timing/length/CPS flags, next actions.

Reads captions.srt if present. Parses cues, extracts timing/duration/CPS/line lengths,
flags fast/slow CPS, long/short cues, near-max lines, large gaps, summarizes,
and prints recommended next tools.
Soft only; no invented content, no writes, no secrets.
Reduces captions spot-check labor (3–6 min) that feeds the publish path.
Complements caption_labor_action_plan.py and caption_spotcheck_assistant.py.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

MAX_LINE = 42
NEAR_MAX = 38
LONG_CUE_S = 4.0
SHORT_CUE_S = 0.8
LARGE_GAP_S = 1.5
FAST_CPS = 21.0
SLOW_CPS = 8.0

CUE_RE = re.compile(
    r"(\d+)\s*\n(\d{2}:\d{2}:\d{2},\d{3}) --> (\d{2}:\d{2}:\d{2},\d{3})\s*\n(.*?)(?=\n\n|\Z)",
    re.S,
)


def _seconds(stamp: str) -> float:
    h, m, rest = stamp.split(":")
    s, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0


def parse_cues(text: str) -> list[dict]:
    cues = []
    for match in CUE_RE.finditer(text.strip() + "\n"):
        body = match.group(4).strip("\n")
        lines = [line.strip() for line in body.splitlines() if line.strip()]
        chars = sum(len(line) for line in lines)
        start = _seconds(match.group(2))
        end = _seconds(match.group(3))
        dur = max(0.001, end - start)
        cps = chars / dur
        cues.append(
            {
                "index": int(match.group(1)),
                "start": start,
                "end": end,
                "dur": dur,
                "chars": chars,
                "cps": round(cps, 1),
                "lines": lines,
            }
        )
    return cues


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft combined captions check: extraction, timing/CPS/length flags, next actions (no invent)"
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("CAPTIONS FULL CHECK (soft; extraction + timing/CPS/length flags + next actions)")
    print(f"Packet: {packet}")
    print("Combines cue extraction, CPS/duration/line-length/gap flags, summary, and next-tool recommendations.")
    print("Complements caption_labor_action_plan.py and caption_spotcheck_assistant.py. Use before publish prep.")
    print("=" * 76)
    print()

    path = packet / "captions.srt"
    if not path.is_file():
        print("## CAPTIONS FILE: missing")
        print("(no captions.srt — expected after alignment)")
        print()
        print("## RECOMMENDED NEXT")
        print(f"- hard gate: python3 tools/caption_gate.py {packet}")
        print(f"- estimate: python3 tools/captions_estimate_srt.py {packet}")
        print("- do not invent cues")
        print()
        print("Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
        return 0

    text = path.read_text(encoding="utf-8", errors="replace")
    cues = parse_cues(text)
    if not cues:
        print("## CAPTIONS FILE: unparseable (no cues extracted)")
        print()
        print("## RECOMMENDED NEXT")
        print(f"- hard gate: python3 tools/caption_gate.py {packet}")
        return 0

    print(f"## SOURCE: captions.srt ({len(cues)} cues)")
    print()

    flags = []
    issues = []
    prev_end = 0.0
    total_chars = 0
    total_dur = 0.0

    for cue in cues:
        start = cue["start"]
        end = cue["end"]
        dur = cue["dur"]
        cps = cue["cps"]
        lines = cue["lines"]
        total_chars += cue["chars"]
        total_dur += dur
        cue_flags = []
        if cps > FAST_CPS:
            cue_flags.append(f"fast_{cps}cps")
            flags.append("fast_cps")
        if cps < SLOW_CPS and dur > 1.5:
            cue_flags.append(f"slow_{cps}cps")
            flags.append("slow_cps")
        if dur > LONG_CUE_S:
            cue_flags.append(f"long_{dur:.1f}s")
            flags.append("long_cue")
        if 0 < dur < SHORT_CUE_S:
            cue_flags.append(f"short_{dur:.1f}s")
            flags.append("short_cue")
        if any(len(ln) >= NEAR_MAX for ln in lines):
            cue_flags.append("near_max_line")
            flags.append("near_max")
        gap = start - prev_end
        if gap > LARGE_GAP_S and prev_end > 0:
            cue_flags.append(f"gap_{gap:.1f}s")
            flags.append("large_gap")
        if cue_flags:
            preview = " | ".join(lines)[:40]
            issues.append((cue["index"], cue_flags, preview, start))
        prev_end = end

    # Unique flags
    unique_flags = sorted(set(flags))

    print("## EXTRACTED SUMMARY")
    avg_cps = total_chars / total_dur if total_dur > 0 else 0
    print(f"- Cues: {len(cues)}")
    print(f"- Total duration: {total_dur:.1f}s")
    print(f"- Avg CPS: {avg_cps:.1f}")
    print(f"- Fast CPS cues: {sum(1 for c in cues if c['cps'] > FAST_CPS)}")
    print(f"- Long cues: {sum(1 for c in cues if c['dur'] > LONG_CUE_S)}")
    print(f"- Near-max lines: {sum(1 for c in cues if any(len(ln) >= NEAR_MAX for ln in c['lines']))}")
    print()

    print("## FLAGS")
    if unique_flags:
        for f in unique_flags:
            print(f"- {f}")
    else:
        print("- No strong timing/length/CPS flags")
    print()

    if issues:
        print("## SAMPLE ISSUES (first 5)")
        for idx, fl, prev, st in issues[:5]:
            print(f"- Cue {idx} (~{st:.1f}s): {', '.join(fl)} | '{prev}'")
        print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    if unique_flags:
        print(f"- labor plan: python3 tools/caption_labor_action_plan.py {p}")
        print(f"- spotcheck: python3 tools/caption_spotcheck_assistant.py {p}")
    print(f"- quality summary: python3 tools/caption_quality_summary.py {p}")
    print(f"- hard gate: python3 tools/caption_gate.py {p}")
    print("- re-run this after edits")
    print()
    print("Human verifies readability and accuracy. Do not invent cues or timings.")
    print("Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
