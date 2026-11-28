#!/usr/bin/env python3
"""Print a structured human-friendly experiment spot-check list.

Parses existing experiment_baseline.json and/or experiment_decision.json in a packet
(does not rewrite or invent content). Prints field presence, lengths, and soft flags
(missing files, placeholders, invalid change/decision, short reason/source, non-numeric baseline)
so a human can scan faster than opening the raw JSON. Hard gates remain elsewhere
(experiment_loop.py, observation window, real metrics). Reduces recurring experiment decide
review minutes across future videos.
Does not call YouTube, does not encode, does not write files.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ALLOWED_CHANGES = (
    "hook",
    "mechanism_framing",
    "example_density",
    "title_promise",
    "visual_explanation",
    "pacing",
    "cta",
    "topic_selection",
)
RECORDED_DECISIONS = ("keep", "discard", "retest")
REJECTED_SOURCES = {"invented", "assumed", "placeholder", "guess", "template"}


def _load_json(path: Path) -> tuple[dict | None, str]:
    if not path.is_file():
        return None, "missing"
    try:
        data = json.loads(path.read_text(encoding="utf-8", errors="replace"))
    except json.JSONDecodeError as e:
        return None, f"invalid json: {e}"
    if not isinstance(data, dict):
        return None, "not an object"
    return data, "ok"


def _is_placeholder(text: str) -> bool:
    low = text.lower()
    return any(k in low for k in ("template", "placeholder", "invented", "assumed", "guess", "replace with"))


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Print structured experiment spot-check list (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}")
        return 1

    print("EXPERIMENT SPOTCHECK ASSISTANT (structured review list; no invent, no write)")
    print(f"Packet: {packet}")
    print("Sources: experiment_baseline.json, experiment_decision.json (if present)")
    print("Hard gates remain: experiment_loop.py, real provider_video_id + metrics, observation window.")
    print("Do not invent baselines, decisions, or metrics.")
    print("=" * 70)
    print()

    flags = []
    baseline_path = packet / "experiment_baseline.json"
    decision_path = packet / "experiment_decision.json"

    # Baseline
    baseline, b_status = _load_json(baseline_path)
    print(f"Baseline file: {baseline_path.name} ({b_status})")
    if baseline is None:
        if b_status == "missing":
            flags.append("missing_baseline_file")
            print("  (no experiment_baseline.json; starters exist but do not invent)")
        else:
            flags.append(f"baseline_{b_status.replace(' ', '_')}")
    else:
        hyp = str(baseline.get("hypothesis") or "").strip()
        change = str(baseline.get("change") or "").strip()
        metric = str(baseline.get("primary_metric") or "").strip()
        source = str(baseline.get("source") or "").strip()
        base_val = baseline.get("baseline")
        print(f"  hypothesis ({len(hyp)} chars): {hyp[:100]}{'...' if len(hyp) > 100 else ''}")
        print(f"  change: {change or '(missing)'}")
        print(f"  primary_metric: {metric or '(missing)'}")
        print(f"  baseline: {base_val!r}")
        print(f"  source ({len(source)} chars): {source[:100]}{'...' if len(source) > 100 else ''}")
        if not hyp or _is_placeholder(hyp):
            flags.append("baseline_hypothesis_placeholder_or_empty")
        if change not in ALLOWED_CHANGES:
            flags.append("baseline_change_not_allowed")
        if not metric:
            flags.append("baseline_metric_missing")
        if base_val is None or (isinstance(base_val, str) and not base_val.strip()):
            flags.append("baseline_value_missing_or_null")
        elif not isinstance(base_val, (int, float)) and not (isinstance(base_val, str) and base_val.replace('.', '', 1).isdigit()):
            flags.append("baseline_value_non_numeric")
        if not source or _is_placeholder(source) or source.lower() in REJECTED_SOURCES:
            flags.append("baseline_source_placeholder_or_rejected")
        if baseline.get("_template"):
            flags.append("baseline_still_template")

    print()
    # Decision
    decision, d_status = _load_json(decision_path)
    print(f"Decision file: {decision_path.name} ({d_status})")
    if decision is None:
        if d_status == "missing":
            flags.append("missing_decision_file")
            print("  (no experiment_decision.json; only record after real comparison)")
        else:
            flags.append(f"decision_{d_status.replace(' ', '_')}")
    else:
        dec = str(decision.get("decision") or "").strip().lower()
        reason = str(decision.get("reason") or "").strip()
        d_source = str(decision.get("source") or "").strip()
        d_metric = str(decision.get("primary_metric") or "").strip()
        print(f"  decision: {dec or '(missing)'}")
        print(f"  reason ({len(reason)} chars): {reason[:100]}{'...' if len(reason) > 100 else ''}")
        print(f"  source ({len(d_source)} chars): {d_source[:100]}{'...' if len(d_source) > 100 else ''}")
        print(f"  primary_metric: {d_metric or '(missing)'}")
        if dec not in RECORDED_DECISIONS:
            flags.append("decision_not_recorded_type")
        if not reason or _is_placeholder(reason) or len(reason) < 20:
            flags.append("decision_reason_short_or_placeholder")
        if not d_source or _is_placeholder(d_source) or d_source.lower() in REJECTED_SOURCES:
            flags.append("decision_source_placeholder_or_rejected")
        if decision.get("_template"):
            flags.append("decision_still_template")

    print()
    if flags:
        print("Soft flags (human still verifies; do not invent):")
        for f in flags:
            print(f"  - {f}")
    else:
        print("No soft flags raised.")
    print()
    print("These flags are soft hints only. Real metrics and observation window required before decisions.")
    print("Spot-check time is reduced by scanning this list instead of the raw JSON files.")
    print("See docs/experiments.md and tools/experiment_loop.py.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
