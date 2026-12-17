#!/usr/bin/env python3
"""Print a prioritized soft action plan for the media QA / readiness stage.

Invokes tools/media_qa.py (read-only, fail-closed) on the packet, extracts FAIL
checks, and surfaces soft flags + concrete next actions. Soft only; no invent,
no write, no encode, no secrets. Reduces recurring human minutes on interpreting
detailed media_qa output before assembly or upload.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MEDIA_QA = ROOT / "tools" / "media_qa.py"
TIMEOUT = 20


def run_media_qa(packet: Path) -> tuple[int, str]:
    try:
        proc = subprocess.run(
            [sys.executable, str(MEDIA_QA), str(packet)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=TIMEOUT,
            check=False,
        )
        out = ((proc.stdout or "") + "\n" + (proc.stderr or "")).strip()
        return proc.returncode, out
    except subprocess.TimeoutExpired:
        return 1, f"TIMEOUT after {TIMEOUT}s"
    except Exception as exc:  # noqa: BLE001
        return 1, f"EXCEPTION {type(exc).__name__}: {exc}"


def extract_fails(output: str) -> list[str]:
    fails = []
    for line in output.splitlines():
        m = re.match(r"- FAIL (\w+):", line.strip())
        if m:
            fails.append(m.group(1))
    return fails


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prioritized soft action plan for media QA / readiness (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("QA LABOR ACTION PLAN (soft prioritized media QA / readiness; no invent)")
    print(f"Packet: {packet}")
    print("Source: tools/media_qa.py (read-only invocation)")
    print("Soft only; no invent, no write, no encode, no secrets, no dispatch.")
    print("Hard gate remains media_qa.py itself (exit 0 on PASS, 2 on FAIL).")
    print("=" * 76)
    print()

    code, out = run_media_qa(packet)
    fails = extract_fails(out) if code in (0, 2) else ["media_qa_invocation_failed"]

    print("## MEDIA_QA SUMMARY")
    if code == 0:
        print("- media_qa gate: PASS")
    elif code == 2:
        print("- media_qa gate: FAIL")
    else:
        print(f"- media_qa invocation: exit {code}")
    if fails:
        print(f"- Soft flags: {', '.join(fails)}")
    else:
        print("- Soft flags: none")
    print()

    print("## PRIORITIZED ACTIONS (highest priority first; soft only)")
    if not fails:
        print("- No soft flags from media_qa. Local readiness looks clear.")
        print("- Prefer assembly_labor_action_plan.py or human OAuth for publish.")
    else:
        # Prioritize common high-impact fails
        high = {"selected_vo_present", "vo_decodable", "cards_present", "cards_1920x1080", "ready_to_assemble"}
        for f in fails:
            print(f"- Address FAIL {f}")
            if f == "selected_vo_present":
                print("  Action: place authorized selected take under packet vo/ (see narration_labor_action_plan.py). Do not invent.")
            elif f in ("vo_decodable", "vo_peak", "vo_rms", "vo_silence", "vo_clip"):
                print("  Action: inspect or re-record/replace the Selected VO; re-run media_qa. Soft level reports only; hard gates are peak/rms/silence/clip when WAV.")
            elif f in ("cards_present", "cards_1920x1080"):
                print("  Action: generate or place 1920x1080 cards per assets.md (see cards_labor_action_plan.py; do not commit pngs).")
            elif f == "ready_to_assemble":
                print("  Action: complete VO + cards then re-check timeline.py / assemble.py dry-run.")
            elif f == "export_decodable":
                print("  Action: after gates pass, run assemble.py --execute only when ready_to_assemble=yes and media_qa PASS.")
            elif f == "media_qa_invocation_failed":
                print("  Action: check packet path and tools/media_qa.py directly.")
            else:
                print("  Action: review the FAIL detail in media_qa output and fix the underlying asset.")
    print()

    print("## RECOMMENDED NEXT (copy-paste ready)")
    p = str(packet)
    print(f"- re-run media QA: python3 tools/media_qa.py {p}")
    print(f"- assembly plan: python3 tools/assembly_labor_action_plan.py {p}")
    print(f"- narration plan: python3 tools/narration_labor_action_plan.py {p}")
    print(f"- cards plan: python3 tools/cards_labor_action_plan.py {p}")
    print()
    print("This plan reduces free-form interpretation of media_qa output. Soft only. Do not invent media.")
    print("Primary remaining step remains human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
