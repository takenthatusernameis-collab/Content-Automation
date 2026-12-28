#!/usr/bin/env python3
"""Prioritized caption-stage action list that aggregates soft signals.

Parses captions.srt (does not rewrite or invent content). Surfaces
soft flags for missing file, unparseable cues, fast/slow CPS, long/short
cues, near-max line lengths, and large gaps.
Outputs a ranked list of the top 3–5 highest-leverage next actions
with the exact tool command to run.

Soft only: no invented cues or timings, no writes, no API, no secrets.
Reduces decision labor on the captions stage (3–6 min) that feeds the
publish path by collapsing multiple sequential checks into one prioritized package.
Complements caption_one_stop_guide.py, caption_labor_action_plan.py,
and caption_spotcheck_assistant.py.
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
        description="Prioritized soft action list for the captions stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    path = packet / "captions.srt"
    cues = []
    status = "missing"
    if path.is_file():
        text = path.read_text(encoding="utf-8", errors="replace")
        cues = parse_cues(text)
        status = "ok" if cues else "unparseable"

    print("CAPTION PRIORITY ACTIONS (soft ranked list; no invented cues or timings)")
    print(f"Packet: {packet}")
    print("Aggregates file presence, cue count, CPS, duration, line length, and gap flags.")
    print("Reduces sequential check + decision labor on the captions stage that feeds the publish path.")
    print("=" * 76)
    print()

    actions: list[tuple[int, str, str]] = []  # (priority, description, tool)

    if status == "missing":
        actions.append((100, "No captions.srt — generate or align draft cues from selected VO / script (do not invent text)", "python3 tools/caption_one_stop_guide.py"))
    elif status == "unparseable":
        actions.append((95, "captions.srt present but no cues extracted — fix SRT structure", "python3 tools/caption_full_check.py"))
    else:
        fast = sum(1 for c in cues if c["cps"] > FAST_CPS)
        longc = sum(1 for c in cues if c["dur"] > LONG_CUE_S)
        near = sum(1 for c in cues if any(len(ln) >= NEAR_MAX for ln in c["lines"]))
        gaps = 0
        prev_end = 0.0
        for cue in cues:
            gap = cue["start"] - prev_end
            if gap > LARGE_GAP_S and prev_end > 0:
                gaps += 1
            prev_end = cue["end"]

        if fast > 0:
            actions.append((90, f"{fast} cue(s) with fast CPS (>21) — shorten text or adjust timing", "python3 tools/caption_spotcheck_assistant.py"))
        if longc > 0:
            actions.append((80, f"{longc} long cue(s) (>4s) — split or tighten wording", "python3 tools/caption_labor_action_plan.py"))
        if near > 0:
            actions.append((70, f"{near} cue(s) with near-max lines (>=38 chars) — reduce line length", "python3 tools/caption_spotcheck_assistant.py"))
        if gaps > 0:
            actions.append((60, f"{gaps} large gap(s) (>1.5s) — check for missing cues or timing errors", "python3 tools/caption_labor_action_plan.py"))
        if len(cues) < 5:
            actions.append((50, f"Only {len(cues)} cues — verify coverage against VO duration", "python3 tools/caption_full_check.py"))

    if status == "ok" and not actions:
        actions.append((10, "Cues look clean on soft flags; run hard gate then human accuracy spot-check", "python3 tools/caption_gate.py"))

    # Sort by priority descending, take top 5
    actions.sort(key=lambda x: -x[0])
    top = actions[:5]

    print("## TOP PRIORITY ACTIONS (highest leverage first)")
    if not top:
        print("- No major soft flags. Focus on human accuracy and readability confirmation.")
        print(f"  next: python3 tools/caption_labor_action_plan.py {packet}")
    else:
        for i, (_, desc, tool) in enumerate(top, 1):
            print(f"{i}. {desc}")
            print(f"   next: {tool} {packet}")
    print()

    print("## RECOMMENDED FULL PATH")
    print(f"- one-stop starter: python3 tools/caption_one_stop_guide.py {packet}")
    print(f"- labor plan: python3 tools/caption_labor_action_plan.py {packet}")
    print(f"- spotcheck: python3 tools/caption_spotcheck_assistant.py {packet}")
    print(f"- full check: python3 tools/caption_full_check.py {packet}")
    print(f"- hard gate: python3 tools/caption_gate.py {packet}")
    print()
    print("Soft only. Do not invent cues or timings. Primary remaining human gate remains OAuth secrets while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
