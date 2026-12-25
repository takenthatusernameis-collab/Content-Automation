#!/usr/bin/env python3
"""One-stop soft guide for captions spot-check.

Extracts existing captions.srt cues if present, prints a copy-paste
spot-check checklist with guiding questions for accuracy, timing,
readability, and flagged issues. Soft only; no invented cues or timings,
no writes, no API, no secrets.

Reduces sequential tool runs and decision labor on the captions stage
(3–6 min) that feeds the publish path by delivering a complete starting
package. Complements caption_full_check.py and caption_labor_action_plan.py.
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
        description="One-stop soft guide for captions spot-check (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("CAPTIONS ONE-STOP GUIDE (soft; copy-paste ready; no invented cues)")
    print(f"Packet: {packet}")
    print("Combines existing cues + spot-check checklist + guiding questions + next commands.")
    print("Reduces sequential runs on the captions stage that feeds the publish path.")
    print("=" * 76)
    print()

    path = packet / "captions.srt"
    cues = []
    if path.is_file():
        text = path.read_text(encoding="utf-8", errors="replace")
        cues = parse_cues(text)

    print("## EXTRACTED STATE")
    print(f"- Captions file: {'present' if path.is_file() else 'missing'}")
    print(f"- Cues extracted: {len(cues)}")
    if cues:
        fast = sum(1 for c in cues if c["cps"] > FAST_CPS)
        longc = sum(1 for c in cues if c["dur"] > LONG_CUE_S)
        near = sum(1 for c in cues if any(len(ln) >= NEAR_MAX for ln in c["lines"]))
        print(f"- Soft flags summary: fast CPS={fast}, long cues={longc}, near-max lines={near}")
    print()

    print("## CAPTIONS SPOT-CHECK CHECKLIST (paste into notes; fill only with real observations)")
    print()
    print("# Captions spot-check notes")
    print()
    print("## 1. Accuracy against script / words")
    print("- Matches spoken words: [yes/no after human listen]")
    print("  Guiding questions:")
    print("  - Do the cue texts match the selected VO take without added or omitted phrases?")
    print("  - Are proper nouns, numbers, and mechanism terms exact?")
    print()
    print("## 2. Timing and readability")
    print("- CPS within comfort: [scan for >21]")
    print("- Line lengths: [prefer <38 chars]")
    print("- Gaps: [check large silent gaps for missing cues]")
    print("  Guiding questions:")
    print("  - Does any cue feel rushed or drag when read aloud?")
    print("  - Are line breaks natural for spoken delivery?")
    print()
    print("## 3. Flagged issues (from existing tools)")
    if cues:
        issues = []
        prev_end = 0.0
        for cue in cues:
            flags = []
            if cue["cps"] > FAST_CPS:
                flags.append(f"fast_{cue['cps']}cps")
            if cue["dur"] > LONG_CUE_S:
                flags.append(f"long_{cue['dur']:.1f}s")
            if any(len(ln) >= NEAR_MAX for ln in cue["lines"]):
                flags.append("near_max")
            gap = cue["start"] - prev_end
            if gap > LARGE_GAP_S and prev_end > 0:
                flags.append(f"gap_{gap:.1f}s")
            if flags:
                preview = " | ".join(cue["lines"])[:40]
                issues.append((cue["index"], flags, preview, cue["start"]))
            prev_end = cue["end"]
        if issues:
            print("- Sample flagged cues (first 5):")
            for idx, fl, prev, st in issues[:5]:
                print(f"  - Cue {idx} (~{st:.1f}s): {', '.join(fl)} | '{prev}'")
            print("  Guiding questions:")
            print("  - Which of these can be fixed by shortening text or adjusting timing without inventing content?")
            print("  - Leave hard failures to caption_gate.py.")
        else:
            print("- No strong soft flags detected in current cues.")
    else:
        print("- No cues present. Do not invent. Generate or align first.")
    print()
    print("## 4. Human verification")
    print("- Readability confirmed: [yes after visual + audio spot-check]")
    print("- Ready for publish prep: [only after gate PASS]")
    print()

    print("## SOFT READINESS HINTS")
    print("- Do not invent cue text or timings.")
    print("- Primary remaining step is still the human OAuth while STALL_OAUTH_IDLE.")
    print("- Hard gate remains tools/caption_gate.py.")
    print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- full check: python3 tools/caption_full_check.py {p}")
    print(f"- labor plan: python3 tools/caption_labor_action_plan.py {p}")
    print(f"- spotcheck list: python3 tools/caption_spotcheck_assistant.py {p}")
    print(f"- hard gate: python3 tools/caption_gate.py {p}")
    print(f"- or single next: python3 tools/next_best_action.py {p}")
    print()
    print("Fill the checklist only with real observations after cues exist.")
    print("Do not invent content. Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
