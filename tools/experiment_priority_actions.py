#!/usr/bin/env python3
"""Prioritized experiment-decide action list that aggregates soft signals.

Reads experiment_baseline.json and experiment_decision.json for presence,
placeholder flags, allowed change, numeric baseline, decision type,
reason quality, and source quality.
Outputs a ranked list of the top 3–5 highest-leverage next actions
with the exact tool command to run.

Soft only: no invented baselines, decisions, metrics, or writes; no API; no secrets.
Reduces decision labor on the experiment decide stage (3–7 min) that feeds
the improvement loop by collapsing multiple sequential checks into one
prioritized package.
Complements experiment_one_stop_guide.py, experiment_labor_action_plan.py,
and experiment_spotcheck_assistant.py. Advances post-publish readiness
without credentials.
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
        description="Prioritized soft action list for the experiment decide stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    baseline_path = packet / "experiment_baseline.json"
    decision_path = packet / "experiment_decision.json"
    baseline, b_status = _load_json(baseline_path)
    decision, d_status = _load_json(decision_path)

    hyp = change = metric = source = ""
    base_val = None
    if baseline:
        hyp = str(baseline.get("hypothesis") or "").strip()
        change = str(baseline.get("change") or "").strip()
        metric = str(baseline.get("primary_metric") or "").strip()
        source = str(baseline.get("source") or "").strip()
        base_val = baseline.get("baseline")

    dec = reason = d_source = ""
    if decision:
        dec = str(decision.get("decision") or "").strip().lower()
        reason = str(decision.get("reason") or "").strip()
        d_source = str(decision.get("source") or "").strip()

    print("EXPERIMENT PRIORITY ACTIONS (soft ranked list; no invented baselines or decisions)")
    print(f"Packet: {packet}")
    print("Aggregates baseline/decision presence, placeholder flags, allowed change, numeric value, reason quality, and source quality.")
    print("Reduces sequential check + decision labor on the experiment decide stage that feeds the improvement loop.")
    print("=" * 76)
    print()

    actions: list[tuple[int, str, str]] = []  # (priority, description, tool)

    if b_status == "missing":
        actions.append((100, "No experiment_baseline.json — generate skeleton from idea then fill with real numeric baseline and documented source (do not invent)", "python3 tools/experiment_baseline_starter.py"))
    elif b_status != "ok":
        actions.append((95, f"Baseline file invalid ({b_status}) — fix JSON structure", "python3 tools/experiment_one_stop_guide.py"))
    else:
        if not hyp or _is_placeholder(hyp):
            actions.append((90, "Baseline hypothesis empty or placeholder — replace with real hypothesis", "python3 tools/experiment_one_stop_guide.py"))
        if change not in ALLOWED_CHANGES:
            actions.append((85, f"Baseline change '{change}' not in allowed set — use one of hook/mechanism_framing/etc.", "python3 tools/experiment_one_stop_guide.py"))
        if not metric:
            actions.append((80, "Primary metric missing — name one aligned to the change", "python3 tools/experiment_metric_suggest.py"))
        if base_val is None or (isinstance(base_val, str) and not base_val.strip()):
            actions.append((75, "Baseline value missing or null — set real numeric value from documented source", "python3 tools/experiment_one_stop_guide.py"))
        elif not isinstance(base_val, (int, float)) and not (
            isinstance(base_val, str) and base_val.replace(".", "", 1).isdigit()
        ):
            actions.append((70, "Baseline value non-numeric — must be a real number", "python3 tools/experiment_one_stop_guide.py"))
        if not source or _is_placeholder(source) or source.lower() in REJECTED_SOURCES:
            actions.append((65, "Baseline source placeholder/rejected/empty — document real source", "python3 tools/experiment_one_stop_guide.py"))
        if baseline.get("_template"):
            actions.append((60, "Baseline still marked as template — edit and remove template flag after real fill", "python3 tools/experiment_one_stop_guide.py"))

    if d_status == "missing":
        actions.append((50, "No experiment_decision.json yet — create only after real comparison and observation window (do not invent)", "python3 tools/experiment_decision_starter.py"))
    elif d_status != "ok":
        actions.append((45, f"Decision file invalid ({d_status}) — fix JSON", "python3 tools/experiment_one_stop_guide.py"))
    else:
        if dec not in RECORDED_DECISIONS:
            actions.append((40, f"Decision '{dec}' not keep/discard/retest — record only after real evidence", "python3 tools/experiment_one_stop_guide.py"))
        if not reason or _is_placeholder(reason) or len(reason) < 20:
            actions.append((35, "Decision reason short or placeholder — ground in actual comparison", "python3 tools/experiment_one_stop_guide.py"))
        if not d_source or _is_placeholder(d_source) or d_source.lower() in REJECTED_SOURCES:
            actions.append((30, "Decision source placeholder/rejected — document real source", "python3 tools/experiment_one_stop_guide.py"))
        if decision.get("_template"):
            actions.append((25, "Decision still template — edit after real review", "python3 tools/experiment_one_stop_guide.py"))

    if b_status == "ok" and d_status == "ok" and not actions:
        actions.append((10, "Baseline and decision look filled; run full readiness then proceed only with real evidence", "python3 tools/experiment_loop_readiness.py"))

    # Sort by priority descending, take top 5
    actions.sort(key=lambda x: -x[0])
    top = actions[:5]

    print("## TOP PRIORITY ACTIONS (highest leverage first)")
    if not top:
        print("- No major soft flags. Focus on human confirmation of real metrics and grounded reason.")
        print(f"  next: python3 tools/experiment_labor_action_plan.py {packet}")
    else:
        for i, (_, desc, tool) in enumerate(top, 1):
            print(f"{i}. {desc}")
            print(f"   next: {tool} {packet}")
    print()

    print("## RECOMMENDED FULL PATH")
    print(f"- one-stop starter: python3 tools/experiment_one_stop_guide.py {packet}")
    print(f"- baseline skeleton: python3 tools/experiment_baseline_starter.py {packet}")
    print(f"- decision skeleton: python3 tools/experiment_decision_starter.py {packet}")
    print(f"- metric suggest: python3 tools/experiment_metric_suggest.py {packet}")
    print(f"- labor plan: python3 tools/experiment_labor_action_plan.py {packet}")
    print(f"- readiness: python3 tools/experiment_loop_readiness.py {packet}")
    print()
    print("Soft only. Do not invent baselines, decisions, or metrics. Primary remaining human gate remains OAuth secrets while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
