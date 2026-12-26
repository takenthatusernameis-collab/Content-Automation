#!/usr/bin/env python3
"""One-stop soft guide for media QA / readiness.

Extracts presence of media_qa.txt or qa_report.md, reports basic status
(PASS/FAIL if detectable), and prints a copy-paste readiness/spot-check
checklist with guiding questions for presence/generation of QA artifacts,
technical quality (hard gate status), sensory quality (interpretation of fails),
and human verification.
Soft only; no invented media, no writes, no encode, no API, no secrets.

Reduces sequential tool runs and decision labor on the QA stage (2–5 min)
that feeds the assembly and publish path by delivering a complete starting package.
Complements qa_labor_action_plan.py and media_qa.py.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


def _extract_status(text: str) -> str:
    low = text.lower()
    if "gate: pass" in low or "overall: pass" in low or re.search(r"\bPASS\b", text):
        return "PASS"
    if "gate: fail" in low or "overall: fail" in low or re.search(r"\bFAIL\b", text):
        return "FAIL"
    return "unknown"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="One-stop soft guide for media QA / readiness (no invent, no write, no encode)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("QA ONE-STOP GUIDE (soft; copy-paste ready; no invented media or reports)")
    print(f"Packet: {packet}")
    print("Combines existing state + readiness/spot-check checklist + guiding questions + next commands.")
    print("Reduces sequential runs on the Media QA / readiness stage that feeds assembly and publish.")
    print("=" * 76)
    print()

    qa_txt = packet / "media_qa.txt"
    qa_md = packet / "qa_report.md"
    source = "none"
    status = "missing"
    content_preview = ""

    if qa_txt.is_file():
        text = qa_txt.read_text(encoding="utf-8", errors="replace")
        source = "media_qa.txt"
        status = _extract_status(text)
        content_preview = text[:200].replace("\n", " ")
    elif qa_md.is_file():
        text = qa_md.read_text(encoding="utf-8", errors="replace")
        source = "qa_report.md"
        status = _extract_status(text)
        content_preview = text[:200].replace("\n", " ")

    print("## EXTRACTED STATE")
    print(f"- Source: {source}")
    print(f"- Status: {status}")
    if content_preview:
        print(f"- Preview: {content_preview}...")
    flags = []
    if status == "missing":
        flags.append("missing_qa_artifact")
    elif status == "FAIL":
        flags.append("qa_failed")
    elif status == "unknown":
        flags.append("qa_status_unclear")
    print(f"- Flags: {', '.join(flags) if flags else 'none'}")
    print()

    print("## COPY-PASTE READINESS / SPOT-CHECK CHECKLIST")
    print("Use this as a starting package. Answer the guiding questions, then run the next commands.")
    print()
    print("### 1. Presence / generation")
    print("- [ ] media_qa.txt or qa_report.md present?")
    print("  Guiding: Has media_qa.py been run recently and its output captured? Do not invent a PASS.")
    print("- [ ] Hard gate status clear (PASS or specific FAILs)?")
    print()
    print("### 2. Technical quality (hard gates)")
    print("- [ ] Selected VO present, decodable, levels within limits (peak/RMS/silence/clip)?")
    print("- [ ] Cards present at 1920x1080?")
    print("- [ ] Ready to assemble flag set if applicable?")
    print("- [ ] Export/master.mp4 (if present) has valid ftyp and meets format?")
    print("  Guiding: Review exact FAIL lines from media_qa.py; fix root cause, do not bypass.")
    print()
    print("### 3. Sensory / interpretation quality")
    print("- [ ] Any soft flags or warnings understood and addressed or accepted?")
    print("- [ ] QA output aligns with actual files on disk?")
    print()
    print("### 4. Human verification")
    print("- [ ] Spot-checked VO and cards against the report?")
    print("- [ ] Ready to proceed to assembly dry-run or next stage?")
    print()
    print("## NEXT COMMANDS (soft)")
    print(f"python3 tools/qa_labor_action_plan.py {packet}")
    print(f"python3 tools/media_qa.py {packet}")
    print(f"python3 tools/full_qa_report.py {packet}")
    print("python3 tools/next_best_action.py  # or unified views")
    print()
    print("Soft only. Do not invent media, reports, or PASS results. Human verifies hard gates.")
    print("Hard gate remains media_qa.py (exit 0 on PASS, 2 on FAIL).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
