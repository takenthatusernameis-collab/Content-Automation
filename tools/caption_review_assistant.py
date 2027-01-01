#!/usr/bin/env python3
"""Soft caption review assistant for focused human review on the captions stage.

Aggregates soft signals: captions.srt presence, cue count, total duration,
avg CPS, counts of major soft flags (fast CPS, long cues, near-max lines,
large gaps), and rough coverage vs selected take duration if available.
Surfaces a prioritized list of review items so a human can focus the
accuracy/readability spot-check instead of running multiple separate tools.

Soft only: no invented cues or timings; no writes; no generation; no API.
Reduces sequential inspection + decision labor on captions review (compounding
for every future packet). Complements caption_full_check.py,
caption_priority_actions.py, and caption_spotcheck_assistant.py.
"""

from __future__ import annotations

import argparse
import re
import sys
import wave
from pathlib import Path

MAX_LINE = 42
NEAR_MAX = 38
LONG_CUE_S = 4.0
SHORT_CUE_S = 0.8
LARGE_GAP_S = 1.5
FAST_CPS = 21.0
SLOW_CPS = 8.0
MIN_CUES = 8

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


def find_selected_take(packet: Path) -> Path | None:
    vo_dir = packet / "vo"
    if not vo_dir.is_dir():
        return None
    for ext in (".wav", ".flac"):
        candidates = list(vo_dir.glob(f"*-take-selected{ext}"))
        if candidates:
            return candidates[0]
    return None


def wav_duration_seconds(path: Path) -> float | None:
    try:
        with wave.open(str(path), "rb") as wf:
            frames = wf.getnframes()
            rate = wf.getframerate()
            if rate > 0 and frames > 0:
                return round(frames / float(rate), 1)
    except Exception:
        pass
    return None


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft aggregated review signals for captions stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("CAPTION REVIEW ASSISTANT (soft; focused review signals only)")
    print(f"Packet: {packet}")
    print("Aggregates SRT presence, cue stats, flag counts, coverage. No invented cues.")
    print("=" * 76)
    print()

    srt_path = packet / "captions.srt"
    has_srt = srt_path.is_file()
    cues = []
    if has_srt:
        text = srt_path.read_text(encoding="utf-8", errors="replace")
        cues = parse_cues(text)

    take = find_selected_take(packet)
    take_dur = wav_duration_seconds(take) if take and take.suffix.lower() == ".wav" else None

    print("## READINESS")
    print(f"- captions.srt: {'yes' if has_srt else 'NO'}")
    if has_srt:
        if cues:
            total_dur = sum(c["dur"] for c in cues)
            total_chars = sum(c["chars"] for c in cues)
            avg_cps = total_chars / total_dur if total_dur > 0 else 0
            fast = sum(1 for c in cues if c["cps"] > FAST_CPS)
            longc = sum(1 for c in cues if c["dur"] > LONG_CUE_S)
            near = sum(1 for c in cues if any(len(ln) >= NEAR_MAX for ln in c["lines"]))
            gaps = 0
            prev_end = 0.0
            for c in cues:
                if c["start"] - prev_end > LARGE_GAP_S and prev_end > 0:
                    gaps += 1
                prev_end = c["end"]
            print(f"- Cues: {len(cues)}")
            print(f"- Covered duration: {total_dur:.1f}s")
            print(f"- Avg CPS: {avg_cps:.1f}")
            print(f"- Fast CPS cues: {fast}")
            print(f"- Long cues: {longc}")
            print(f"- Near-max lines: {near}")
            print(f"- Large gaps: {gaps}")
        else:
            print("- Cues: unparseable (0 extracted)")
    if take_dur is not None:
        print(f"- Selected take duration: {take_dur}s")
    print()

    print("## PRIORITIZED REVIEW")
    priorities = []
    if not has_srt:
        priorities.append("1. Generate or place captions.srt (caption_one_stop_guide.py or align from VO)")
    elif not cues:
        priorities.append("2. captions.srt present but unparseable; fix structure (caption_full_check.py)")
    else:
        if len(cues) < MIN_CUES:
            priorities.append(f"3. Only {len(cues)} cues; verify full coverage against VO")
        if fast > 3:
            priorities.append(f"4. Many fast CPS cues ({fast}); review readability (caption_spotcheck_assistant.py)")
        if longc > 2:
            priorities.append(f"5. Several long cues ({longc}); consider splits")
        if near > 3:
            priorities.append(f"6. Several near-max lines ({near}); shorten for mobile")
        if gaps > 2:
            priorities.append(f"7. Multiple large gaps ({gaps}); check missing cues or timing")
        if take_dur and total_dur > 0 and abs(total_dur - take_dur) > take_dur * 0.25:
            priorities.append("8. Caption coverage duration differs substantially from take; check alignment")
        priorities.append("9. Human accuracy and readability spot-check of key cues (start/middle/end + flagged)")
    if not priorities:
        priorities.append("Basic soft signals clear. Focus human accuracy confirmation.")

    for p in priorities[:7]:
        print(f"- {p}")
    print()

    print("## NOTES")
    print("- Soft signals only. Human still owns accuracy, wording match to speech, and final approval.")
    print(f"- For cue-by-cue list: python3 tools/caption_spotcheck_assistant.py {packet}")
    print(f"- For full extraction: python3 tools/caption_full_check.py {packet}")
    print("- Do not invent cues or timings. Primary remaining human gate: python3 tools/oauth_complete_guide.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
