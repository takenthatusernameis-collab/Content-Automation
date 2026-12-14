#!/usr/bin/env python3
"""Print a prioritized action plan for the experiment decide stage.

Parses existing experiment_baseline.json and/or experiment_decision.json in a packet
(does not invent or rewrite). Surfaces soft flags for missing files, placeholders,
invalid change/decision, short reason/source, non-numeric baseline.
Produces one focused prioritized list with concrete actions and copy-paste next commands.
Soft informational only.

Reduces recurring human minutes on Experiment decide (est. 3-7 min) by replacing
raw JSON inspection with a prioritized plan that compounds across every future packet.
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
        description="Prioritized soft action plan for experiment decide stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("EXPERIMENT LABOR ACTION PLAN (soft prioritized flags + actions; experiment decide stage)")
    print(f"Packet: {packet}")
    print("Sources: experiment_baseline.json, experiment_decision.json (if present)")
    print("Soft only; no invent, no write. Real metrics and observation window required before decisions.")
    print("Hard gates remain: experiment_loop.py, provider_video_id + metrics.")
    print("=" * 76)
    print()

    flags = []
    priority_items = []
    baseline_path = packet / "experiment_baseline.json"
    decision_path = packet / "experiment_decision.json"

    # Baseline
    baseline, b_status = _load_json(baseline_path)
    print(f"Baseline file: {baseline_path.name} ({b_status})")
    if baseline is None:
        if b_status == "missing":
            flags.append("missing_baseline_file")
            priority_items.append((3, "missing_baseline", "No experiment_baseline.json present"))
            print("  (no experiment_baseline.json; starters exist but do not invent)")
        else:
            flags.append(f"baseline_{b_status.replace(' ', '_')}")
            priority_items.append((2, "baseline_invalid", f"Baseline {b_status}"))
    else:
        hyp = str(baseline.get("hypothesis") or "").strip()
        change = str(baseline.get("change") or "").strip()
        metric = str(baseline.get("primary_metric") or "").strip()
        source = str(baseline.get("source") or "").strip()
        base_val = baseline.get("baseline")
        print(f"  hypothesis ({len(hyp)} chars): {hyp[:80]}{'...' if len(hyp) > 80 else ''}")
        print(f"  change: {change or '(missing)'}")
        print(f"  primary_metric: {metric or '(missing)'}")
        print(f"  baseline: {base_val!r}")
        print(f"  source ({len(source)} chars): {source[:80]}{'...' if len(source) > 80 else ''}")
        if not hyp or _is_placeholder(hyp):
            flags.append("baseline_hypothesis_placeholder_or_empty")
            priority_items.append((2, "hyp_bad", "Hypothesis empty or placeholder"))
        if change not in ALLOWED_CHANGES:
            flags.append("baseline_change_not_allowed")
            priority_items.append((2, "change_bad", f"Change '{change}' not in allowed set"))
        if not metric:
            flags.append("baseline_metric_missing")
            priority_items.append((1, "metric_missing", "Primary metric missing"))
        if base_val is None or (isinstance(base_val, str) and not base_val.strip()):
            flags.append("baseline_value_missing_or_null")
            priority_items.append((2, "value_missing", "Baseline value missing or null"))
        elif not isinstance(base_val, (int, float)) and not (
            isinstance(base_val, str) and base_val.replace(".", "", 1).isdigit()
        ):
            flags.append("baseline_value_non_numeric")
            priority_items.append((2, "value_non_numeric", "Baseline value non-numeric"))
        if not source or _is_placeholder(source) or source.lower() in REJECTED_SOURCES:
            flags.append("baseline_source_placeholder_or_rejected")
            priority_items.append((2, "source_bad", "Baseline source empty/placeholder/rejected"))
        if baseline.get("_template"):
            flags.append("baseline_still_template")
            priority_items.append((1, "still_template", "Baseline still marked as template"))

    print()
    # Decision
    decision, d_status = _load_json(decision_path)
    print(f"Decision file: {decision_path.name} ({d_status})")
    if decision is None:
        if d_status == "missing":
            flags.append("missing_decision_file")
            priority_items.append((2, "missing_decision", "No experiment_decision.json (record only after real comparison)"))
            print("  (no experiment_decision.json; only record after real comparison)")
        else:
            flags.append(f"decision_{d_status.replace(' ', '_')}")
            priority_items.append((2, "decision_invalid", f"Decision {d_status}"))
    else:
        dec = str(decision.get("decision") or "").strip().lower()
        reason = str(decision.get("reason") or "").strip()
        d_source = str(decision.get("source") or "").strip()
        d_metric = str(decision.get("primary_metric") or "").strip()
        print(f"  decision: {dec or '(missing)'}")
        print(f"  reason ({len(reason)} chars): {reason[:80]}{'...' if len(reason) > 80 else ''}")
        print(f"  source ({len(d_source)} chars): {d_source[:80]}{'...' if len(d_source) > 80 else ''}")
        print(f"  primary_metric: {d_metric or '(missing)'}")
        if dec not in RECORDED_DECISIONS:
            flags.append("decision_not_recorded_type")
            priority_items.append((3, "dec_bad", f"Decision '{dec}' not keep/discard/retest"))
        if not reason or _is_placeholder(reason) or len(reason) < 20:
            flags.append("decision_reason_short_or_placeholder")
            priority_items.append((2, "reason_short", "Reason empty/placeholder or <20 chars"))
        if not d_source or _is_placeholder(d_source) or d_source.lower() in REJECTED_SOURCES:
            flags.append("decision_source_placeholder_or_rejected")
            priority_items.append((2, "d_source_bad", "Decision source empty/placeholder/rejected"))
        if decision.get("_template"):
            flags.append("decision_still_template")
            priority_items.append((1, "d_still_template", "Decision still marked as template"))

    flag_str = ", ".join(flags) if flags else "none"
    print()
    print(f"Soft flags: {flag_str}")
    print()

    print("## PRIORITIZED ACTIONS (highest priority first; soft only)")
    if priority_items:
        priority_items.sort(key=lambda x: -x[0])
        for prio, kind, desc in priority_items[:6]:
            print(f"- {desc}")
            if kind == "missing_baseline":
                print("  Action: create experiment_baseline.json only after real baseline is known (do not invent).")
            elif kind == "missing_decision":
                print("  Action: record experiment_decision.json only after comparison with real metrics.")
            elif kind == "hyp_bad":
                print("  Action: write a concrete, non-placeholder hypothesis grounded in evidence.")
            elif kind == "change_bad":
                print("  Action: set change to one of the allowed values (hook, mechanism_framing, etc.).")
            elif kind == "value_missing" or kind == "value_non_numeric":
                print("  Action: set a numeric baseline value from real prior data.")
            elif kind == "source_bad" or kind == "d_source_bad":
                print("  Action: replace placeholder/rejected source with a real documented source.")
            elif kind == "dec_bad":
                print("  Action: set decision to keep, discard, or retest after real comparison.")
            elif kind == "reason_short":
                print("  Action: expand reason to at least 20 concrete characters.")
            else:
                print("  Action: correct the flagged field without inventing metrics.")
    else:
        print("- No strong soft flags. Focus on ensuring real metrics exist before any decision.")
    print()

    print("## RECOMMENDED NEXT (copy-paste ready)")
    p = str(packet)
    print(f"- structured list: python3 tools/experiment_spotcheck_assistant.py {p}")
    print(f"- loop readiness: python3 tools/experiment_loop_readiness.py {p}")
    print()
    print("These targets reduce free-form JSON inspection time. Prefer concrete actions.")
    print("Soft only; human still verifies. Do not invent baselines or decisions.")
    print("Prefer the human OAuth step for publish once local gates pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
