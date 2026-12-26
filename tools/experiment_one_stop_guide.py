#!/usr/bin/env python3
"""One-stop soft guide for the experiment decide stage.

Extracts existing experiment_baseline.json and/or experiment_decision.json,
reports presence, key fields (hypothesis, change, metric, baseline value, decision,
reason), flags common issues (missing, placeholder, invalid, non-numeric),
and prints a copy-paste readiness/spot-check checklist with guiding questions
for presence/generation of artifacts, technical quality (allowed values, numeric,
source), sensory/decision quality (grounded reason), and human verification.
Soft only; no invented baselines, decisions, metrics, or writes, no API, no secrets.

Reduces sequential tool runs and decision labor on the Experiment decide stage
(3–7 min) that feeds the improvement loop by delivering a complete starting package.
Complements experiment_labor_action_plan.py and experiment_spotcheck_assistant.py.
Advances post-publish readiness without credentials.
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
        description="One-stop soft guide for experiment decide stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("EXPERIMENT ONE-STOP GUIDE (soft; copy-paste ready; no invented baselines or decisions)")
    print(f"Packet: {packet}")
    print("Combines existing state + readiness/spot-check checklist + guiding questions + next commands.")
    print("Reduces sequential runs on the Experiment decide stage that feeds the improvement loop.")
    print("=" * 76)
    print()

    baseline_path = packet / "experiment_baseline.json"
    decision_path = packet / "experiment_decision.json"
    baseline, b_status = _load_json(baseline_path)
    decision, d_status = _load_json(decision_path)

    print("## EXTRACTED STATE")
    print(f"- Baseline file: {baseline_path.name} ({b_status})")
    hyp = change = metric = source = ""
    base_val = None
    if baseline:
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
    else:
        print("  (no baseline; do not invent)")

    print(f"- Decision file: {decision_path.name} ({d_status})")
    dec = reason = d_source = ""
    if decision:
        dec = str(decision.get("decision") or "").strip().lower()
        reason = str(decision.get("reason") or "").strip()
        d_source = str(decision.get("source") or "").strip()
        print(f"  decision: {dec or '(missing)'}")
        print(f"  reason ({len(reason)} chars): {reason[:100]}{'...' if len(reason) > 100 else ''}")
        print(f"  source ({len(d_source)} chars): {d_source[:100]}{'...' if len(d_source) > 100 else ''}")
    else:
        print("  (no decision; record only after real comparison)")

    flags = []
    if b_status == "missing":
        flags.append("missing_baseline_file")
    elif b_status != "ok":
        flags.append(f"baseline_{b_status.replace(' ', '_')}")
    else:
        if not hyp or _is_placeholder(hyp):
            flags.append("baseline_hypothesis_placeholder_or_empty")
        if change not in ALLOWED_CHANGES:
            flags.append("baseline_change_not_allowed")
        if not metric:
            flags.append("baseline_metric_missing")
        if base_val is None or (isinstance(base_val, str) and not base_val.strip()):
            flags.append("baseline_value_missing_or_null")
        elif not isinstance(base_val, (int, float)) and not (
            isinstance(base_val, str) and base_val.replace(".", "", 1).isdigit()
        ):
            flags.append("baseline_value_non_numeric")
        if not source or _is_placeholder(source) or source.lower() in REJECTED_SOURCES:
            flags.append("baseline_source_placeholder_or_rejected")
        if baseline.get("_template"):
            flags.append("baseline_still_template")

    if d_status == "missing":
        flags.append("missing_decision_file")
    elif d_status != "ok":
        flags.append(f"decision_{d_status.replace(' ', '_')}")
    else:
        if dec not in RECORDED_DECISIONS:
            flags.append("decision_not_recorded_type")
        if not reason or _is_placeholder(reason) or len(reason) < 20:
            flags.append("decision_reason_short_or_placeholder")
        if not d_source or _is_placeholder(d_source) or d_source.lower() in REJECTED_SOURCES:
            flags.append("decision_source_placeholder_or_rejected")
        if decision.get("_template"):
            flags.append("decision_still_template")

    print(f"- Flags: {', '.join(flags) if flags else 'none'}")
    print()

    print("## COPY-PASTE READINESS / SPOT-CHECK CHECKLIST")
    print("Use this as a starting package. Answer the guiding questions only with real evidence.")
    print("Do not invent baselines, decisions, or metrics.")
    print()
    print("### 1. Presence / generation")
    print("- [ ] experiment_baseline.json present and valid JSON?")
    print("  Guiding: Has a real numeric baseline from documented prior data been recorded? Do not invent.")
    print("- [ ] experiment_decision.json present (only after real comparison)?")
    print("  Guiding: Record decision only after observation window and real metrics comparison.")
    print()
    print("### 2. Technical quality (allowed values, numeric, sources)")
    print("- [ ] Change is one of the allowed set (hook, mechanism_framing, example_density, etc.)?")
    print("- [ ] Primary metric named and baseline value is numeric?")
    print("- [ ] Source is real, documented, non-placeholder, non-rejected?")
    print("  Guiding: experiment_loop.py requires numeric baseline + accepted source before COMPARED.")
    print()
    print("### 3. Decision quality (grounded reason)")
    print("- [ ] Decision is keep / discard / retest?")
    print("- [ ] Reason is at least 20 concrete characters, non-placeholder, evidence-based?")
    print("  Guiding: Reason must reference the actual comparison, not assumption.")
    print()
    print("### 4. Human verification")
    print("- [ ] Baseline and decision match the documented experiment hypothesis and real metrics?")
    print("- [ ] Ready to feed the next packet or keep the mechanism?")
    print()
    print("## NEXT COMMANDS (soft)")
    p = str(packet)
    print(f"python3 tools/experiment_labor_action_plan.py {p}")
    print(f"python3 tools/experiment_spotcheck_assistant.py {p}")
    print(f"python3 tools/experiment_loop_readiness.py {p}")
    print("python3 tools/next_best_action.py  # or unified views")
    print()
    print("Soft only. Do not invent baselines, decisions, or metrics. Human verifies real evidence.")
    print("Hard gates remain experiment_loop.py and real provider metrics after observation window.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
