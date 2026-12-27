#!/usr/bin/env python3
"""One-stop soft guide for timeline / assembly planning readiness and spot-check.

Extracts key status from timeline.py --dry-run (ready_to_assemble, VO presence,
cards mapping, spoken/export estimates, clock) or presence of timeline.md /
assembly_plan.md. Reports flags (not_ready, vo_missing, cards_incomplete,
missing_script, missing_plan). Prints a copy-paste readiness/spot-check checklist
with guiding questions for presence/generation of timeline plan, technical quality
(estimates match VO duration, card placements continuous, no gaps), alignment with
script and format.md, and human verification.
Soft only; no invented cut lists, timings, or media, no writes, no API, no secrets,
no ffmpeg.

Reduces sequential tool runs and decision labor on the Timeline / assembly planning
stage (~1-3 min, part of assembly path) that improves cut accuracy and export readiness
by delivering a complete starting package. Complements timeline.py, timeline_labor_action_plan.py,
and timeline_spotcheck_assistant.py.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="One-stop soft guide for timeline / assembly planning (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("TIMELINE ONE-STOP GUIDE (soft; copy-paste ready; no invented cuts or timings)")
    print(f"Packet: {packet}")
    print("Combines existing state + readiness/spot-check checklist + guiding questions + next commands.")
    print("Reduces sequential runs on the Timeline / assembly planning stage that improves cut accuracy and export readiness.")
    print("=" * 76)
    print()

    has_timeline = (packet / "timeline.md").is_file() or (packet / "assembly_plan.md").is_file()
    has_script = (packet / "script.md").is_file()

    print("## EXTRACTED STATE")
    print(f"- timeline.md or assembly_plan.md present: {has_timeline}")
    print(f"- script.md present: {has_script}")

    flags = []
    ready = "unknown"
    vo_on_disk = "unknown"
    cards = "unknown"
    spoken = "unknown"
    export = "unknown"
    clock = "unknown"

    if has_script:
        cmd = [sys.executable, str(TOOLS / "timeline.py"), str(packet), "--dry-run"]
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=60,
                cwd=str(ROOT),
            )
            output = result.stdout + (result.stderr or "")
            for line in output.splitlines():
                line_s = line.strip()
                line_l = line_s.lower()
                if line_l.startswith("ready_to_assemble:"):
                    ready = line.split(":", 1)[1].strip()
                elif line_l.startswith("vo_on_disk:"):
                    vo_on_disk = line.split(":", 1)[1].strip()
                elif line_l.startswith("cards:"):
                    cards = line.split(":", 1)[1].strip()
                elif line_l.startswith("spoken:"):
                    spoken = line.split(":", 1)[1].strip()
                elif line_l.startswith("export:"):
                    export = line.split(":", 1)[1].strip()
                elif line_l.startswith("clock:"):
                    clock = line.split(":", 1)[1].strip()
            print(f"- Dry-run ready_to_assemble: {ready}")
            print(f"- VO on disk: {vo_on_disk}")
            print(f"- Cards: {cards}")
            print(f"- Spoken estimate: {spoken}")
            print(f"- Export estimate: {export}")
            print(f"- Clock: {clock}")
        except Exception as e:
            print(f"- timeline.py dry-run failed: {e}")
            flags.append("timeline_run_failed")
    else:
        flags.append("missing_script")

    if not has_timeline:
        flags.append("missing_plan")
    if ready != "yes":
        flags.append("not_ready_to_assemble")
    if vo_on_disk != "yes":
        flags.append("vo_missing")
    if "/" in cards:
        try:
            ready_c, planned_c = cards.split("/", 1)
            if ready_c.strip() != planned_c.strip() and planned_c.strip() not in ("0", ""):
                flags.append("cards_incomplete")
        except ValueError:
            flags.append("cards_unparseable")

    print(f"- Flags: {', '.join(flags) if flags else 'none'}")
    print()

    print("## COPY-PASTE READINESS / SPOT-CHECK CHECKLIST")
    print("Use this as a starting package. Answer the guiding questions only with real evidence.")
    print("Do not invent cut lists, timings, or media placements.")
    print()
    print("### 1. Presence / generation")
    print("- [ ] timeline.md or assembly_plan.md present (from timeline.py --write)?")
    print("  Guiding: Has the dry-run been reviewed and a plan written if desired? Do not invent cuts.")
    print("- [ ] script.md has spoken sections for timing estimates?")
    print()
    print("### 2. Technical quality (estimates, continuity, placements)")
    print("- [ ] Spoken/export estimates align with Selected VO duration (or observed WPM)?")
    print("- [ ] Cards mappings cover all planned beats without gaps or overlaps?")
    print("- [ ] ready_to_assemble=yes (VO present, cards complete)?")
    print("  Guiding: Cross-check with format.md timing rules and actual media on disk. No invented holds.")
    print()
    print("### 3. Alignment quality")
    print("- [ ] Cut points match script section boundaries or intentional holds?")
    print("- [ ] No unexplained clock drift between spoken and export estimates?")
    print("  Guiding: Review against script.md WORDS and assets.md card needs.")
    print()
    print("### 4. Human verification")
    print("- [ ] Plan is ready for assembly dry-run or encode?")
    print("- [ ] Continuity holds across beats (no missing VO segments or card files)?")
    print("- [ ] Ready to proceed to assemble.py once VO and cards are confirmed?")
    print()
    print("## NEXT COMMANDS (soft)")
    p = str(packet)
    print(f"python3 tools/timeline.py {p} --dry-run")
    print(f"python3 tools/timeline_labor_action_plan.py {p}")
    print(f"python3 tools/timeline_spotcheck_assistant.py {p}")
    print(f"python3 tools/timeline.py {p} --write   # only if plan desired")
    print("python3 tools/next_best_action.py  # or unified views")
    print()
    print("Soft only. Do not invent cuts or timings. Human verifies against script, VO, and cards.")
    print("Hard planning remains in timeline.py. Never writes files or runs ffmpeg from this guide.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
