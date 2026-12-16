#!/usr/bin/env python3
"""Print a prioritized soft action plan for the research / claim-sourcing stage.

Checks for research.md / sources.md presence, basic fill status of source tables,
and surfaces concrete next commands. Soft only; no invented sources, no writes,
no secrets, no dispatch. Reduces recurring human minutes on research that feeds
the high-labor script stage by replacing free-form inspection with one focused plan.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def has_filled_sources(text: str) -> bool:
    """Rough soft check: look for a Source column that is not empty/placeholder."""
    if not text:
        return False
    # Simple: look for table rows that have something after a Source-like header
    lines = text.splitlines()
    in_table = False
    source_col = -1
    for line in lines:
        if "|" in line and ("Source" in line or "source" in line):
            parts = [p.strip() for p in line.split("|")]
            for i, p in enumerate(parts):
                if "source" in p.lower() and "fill" not in p.lower():
                    source_col = i
                    in_table = True
                    break
            continue
        if in_table and source_col >= 0 and "|" in line:
            parts = [p.strip() for p in line.split("|")]
            if len(parts) > source_col and parts[source_col] and parts[source_col] not in ("", "-", "(fill)", "fill", "TBD", "todo"):
                return True
    return False


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prioritized soft action plan for research/claim-sourcing stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("RESEARCH LABOR ACTION PLAN (soft prioritized research / claim sourcing; no invent)")
    print(f"Packet: {packet}")
    print("Soft only; no invented sources, no write, no secrets, no dispatch.")
    print("=" * 76)
    print()

    research = packet / "research.md"
    sources = packet / "sources.md"
    idea = packet / "idea.md"
    draft = packet / "draft.md"
    script = packet / "script.md"

    flags = []
    if not idea.is_file():
        flags.append("no_idea.md")
    if not research.is_file():
        flags.append("no_research.md")
    if not sources.is_file():
        flags.append("no_sources.md")

    research_filled = has_filled_sources(research.read_text(encoding="utf-8", errors="replace")) if research.is_file() else False
    sources_filled = has_filled_sources(sources.read_text(encoding="utf-8", errors="replace")) if sources.is_file() else False

    if research.is_file() and not research_filled:
        flags.append("research_sources_unfilled")
    if sources.is_file() and not sources_filled:
        flags.append("sources_unfilled")

    has_draft_or_script = draft.is_file() or script.is_file()

    print("## SOFT FLAGS")
    if flags:
        print("- Soft flags: " + ", ".join(flags))
    else:
        print("- Soft flags: none")
    print()

    print("## PRIORITIZED ACTIONS")
    if "no_idea.md" in flags:
        print("- Create or confirm idea.md first (mechanism, problem, viewer).")
    if "no_research.md" in flags or "no_sources.md" in flags:
        print("- Generate research skeletons: python3 tools/research_package_starter.py " + str(packet))
    if any(f.endswith("_unfilled") for f in flags):
        print("- Fill Source columns with real verifiable citations (do not invent). Then re-run claim_scan.")
    if has_draft_or_script and ("no_research.md" in flags or any(f.endswith("_unfilled") for f in flags)):
        print("- Extract claims for filling: python3 tools/claim_source_table.py " + str(packet))
    if not flags and has_draft_or_script:
        print("- Research files present. Prefer claim_scan then script quality tools.")
    if not flags:
        print("- Local research soft flags clear. Prefer script labor plan or human OAuth.")
    print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- research package: python3 tools/research_package_starter.py {p}")
    print(f"- claim table: python3 tools/claim_source_table.py {p}")
    print(f"- claim scan: python3 tools/claim_scan.py {p}")
    print(f"- script plan: python3 tools/script_labor_action_plan.py {p}")
    print("- Prefer human OAuth step for publish once local gates pass.")
    print()
    print("This plan reduces free-form research inspection. Soft only. Do not invent sources.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
