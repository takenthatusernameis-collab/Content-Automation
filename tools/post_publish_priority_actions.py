#!/usr/bin/env python3
"""Prioritized post-publish action list that aggregates soft signals.

Reads upload_state.json for provider_video_id and privacy, feedback_state.json
for collection status, and checks for experiment_baseline.json presence.
Outputs a ranked list of the top 3–5 highest-leverage next actions
with the exact tool command to run.

Soft only: no invented video IDs, metrics, baselines, or writes; no API; no secrets.
Reduces decision labor on the post-publish stage (3–8 min once an id exists)
that feeds the experiment and optimization loop by collapsing multiple
sequential checks into one prioritized package.
Complements post_publish_one_stop_guide.py, post_publish_full_check.py,
and post_publish_labor_action_plan.py. Advances post-publish readiness
without credentials.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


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


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prioritized soft action list for the post-publish / feedback / experiment stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    upload_path = packet / "upload_state.json"
    feedback_path = packet / "feedback_state.json"
    baseline_path = packet / "experiment_baseline.json"

    upload, u_status = _load_json(upload_path)
    video_id = None
    privacy = None
    if upload:
        video_id = upload.get("provider_video_id") or upload.get("video_id")
        privacy = upload.get("privacy") or upload.get("privacyStatus")

    feedback, f_status = _load_json(feedback_path)
    collected = None
    if feedback:
        collected = feedback.get("collected") or feedback.get("status")

    has_baseline = baseline_path.is_file()

    print("POST-PUBLISH PRIORITY ACTIONS (soft ranked list; no invented IDs or metrics)")
    print(f"Packet: {packet}")
    print("Aggregates upload_state video id/privacy, feedback collection status, and experiment baseline presence.")
    print("Reduces sequential check + decision labor on the post-publish stage that feeds experiment.")
    print("=" * 76)
    print()

    actions: list[tuple[int, str, str]] = []  # (priority, description, tool)

    if not video_id:
        actions.append((100, "No provider_video_id yet — complete the human OAuth step and one execute=true dispatch first (do not invent an id)", "python3 tools/oauth_complete_guide.py"))
    else:
        if privacy and str(privacy).lower() != "private":
            actions.append((90, f"Privacy is '{privacy}' (expected private until observation window closes)", "python3 tools/post_publish_full_check.py"))
        if f_status == "missing" or not collected:
            actions.append((80, "Feedback not yet collected — after real id + >=10-day observation window, dispatch collect_feedback=true (do not invent metrics)", "python3 tools/post_publish_one_stop_guide.py"))
        if not has_baseline:
            actions.append((70, "No experiment_baseline.json — generate skeleton then fill with real Studio metric and documented source", "python3 tools/experiment_baseline_starter.py"))
        if video_id and collected and has_baseline:
            actions.append((40, "Id + feedback + baseline present; review full check then proceed to comparison/decision only with real evidence", "python3 tools/post_publish_full_check.py"))

    # Sort by priority descending, take top 5
    actions.sort(key=lambda x: -x[0])
    top = actions[:5]

    print("## TOP PRIORITY ACTIONS (highest leverage first)")
    if not top:
        print("- No major soft flags. Focus on human confirmation of observation window and real metrics.")
        print(f"  next: python3 tools/post_publish_labor_action_plan.py {packet}")
    else:
        for i, (_, desc, tool) in enumerate(top, 1):
            print(f"{i}. {desc}")
            print(f"   next: {tool} {packet}")
    print()

    print("## RECOMMENDED FULL PATH")
    print(f"- one-stop starter: python3 tools/post_publish_one_stop_guide.py {packet}")
    print(f"- full check: python3 tools/post_publish_full_check.py {packet}")
    print(f"- labor plan: python3 tools/post_publish_labor_action_plan.py {packet}")
    print(f"- after upload steps: python3 tools/after_upload_steps.py {packet}")
    print(f"- baseline skeleton: python3 tools/experiment_baseline_starter.py {packet}")
    print()
    print("Soft only. Do not invent video ids, metrics, or baselines. Primary remaining human gate remains OAuth secrets while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
