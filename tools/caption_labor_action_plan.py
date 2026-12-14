#!/usr/bin/env python3
"""Print a prioritized action plan for the captions spot-check stage.

Parses captions.srt (does not rewrite or invent content). Surfaces
soft flags for fast/slow CPS, long/short cues, near-max line lengths,
and large gaps. Produces one focused prioritized list with copy-paste
next commands. Soft informational only.

Reduces recurring human minutes on Captions spot-check (est. 3-6 min)
by replacing several separate tool runs with one prioritized plan
that compounds across every future packet. Does not call YouTube,
does not encode, does not write files.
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
        description="Prioritized soft action plan for captions spot-check stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    path = packet / "captions.srt"
    if not path.is_file():
        print(f"No captions.srt in {packet}")
        print("Hard gate: python3 tools/caption_gate.py PATH (exits 2 if absent)")
        return 1

    text = path.read_text(encoding="utf-8", errors="replace")
    cues = parse_cues(text)
    if not cues:
        print("CAPTIONS_UNPARSEABLE (no cues extracted)")
        return 1

    print("CAPTION LABOR ACTION PLAN (soft prioritized flags + actions; captions spot-check stage)")
    print(f"Packet: {packet}")
    print(f"Cues: {len(cues)}")
    print("Soft only; no invent, no write. Hard gate remains caption_gate.py.")
    print("=" * 76)
    print()

    # Collect issues
    issues = []
    prev_end = 0.0
    for cue in cues:
        start = cue["start"]
        end = cue["end"]
        dur = cue["dur"]
        cps = cue["cps"]
        lines = cue["lines"]
        flags = []
        priority = 0
        if cps > FAST_CPS:
            flags.append(f"fast {cps}cps")
            priority += 3
        if cps < SLOW_CPS and dur > 1.5:
            flags.append(f"slow {cps}cps")
            priority += 1
        if dur > LONG_CUE_S:
            flags.append(f"long {dur:.1f}s")
            priority += 2
        if 0 < dur < SHORT_CUE_S:
            flags.append(f"short {dur:.1f}s")
            priority += 1
        if any(len(ln) >= NEAR_MAX for ln in lines):
            flags.append("near_max_line")
            priority += 1
        gap = start - prev_end
        if gap > LARGE_GAP_S and prev_end > 0:
            flags.append(f"gap={gap:.1f}s")
            priority += 1
        if flags:
            preview = " | ".join(lines)[:50]
            issues.append((priority, cue["index"], flags, preview, start))
        prev_end = end

    # Summary counts
    fast = sum(1 for c in cues if c["cps"] > FAST_CPS)
    long = sum(1 for c in cues if c["dur"] > LONG_CUE_S)
    near = sum(1 for c in cues if any(len(ln) >= NEAR_MAX for ln in c["lines"]))
    gaps = sum(1 for i, c in enumerate(cues) if i > 0 and (c["start"] - cues[i-1]["end"]) > LARGE_GAP_S)
    print(f"Summary: {len(cues)} cues | fast CPS: {fast} | long cues: {long} | near-max lines: {near} | large gaps: {gaps}")
    print()

    print("## PRIORITIZED ACTIONS (highest priority first; soft only)")
    if issues:
        issues.sort(key=lambda x: -x[0])
        for prio, idx, flags, preview, start in issues[:8]:
            print(f"- Cue {idx} (~{start:.1f}s): {', '.join(flags)}")
            print(f"  Preview: '{preview}'")
            if "fast" in " ".join(flags):
                print("  Action: shorten text or increase duration so CPS <= 21.")
            if "long" in " ".join(flags):
                print("  Action: split cue or tighten wording.")
            if "near_max" in " ".join(flags):
                print("  Action: reduce line length below 38 chars where possible.")
            if "gap" in " ".join(flags):
                print("  Action: check for missing cue or timing error.")
    else:
        print("- No strong soft flags. Focus on human readability and accuracy.")
    print()

    print("## RECOMMENDED NEXT (copy-paste ready)")
    p = str(packet)
    print(f"- structured list: python3 tools/caption_spotcheck_assistant.py {p}")
    print(f"- quality summary: python3 tools/caption_quality_summary.py {p}")
    print(f"- speed report: python3 tools/caption_speed_report.py {p}")
    print(f"- hard gate: python3 tools/caption_gate.py {p}")
    print()
    print("These targets reduce free-form SRT scanning time. Prefer concrete actions over full re-reads.")
    print("Soft only; human still verifies. Prefer the human OAuth step for publish once local gates pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
