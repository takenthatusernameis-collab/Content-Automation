#!/usr/bin/env python3
"""Soft remaining human-minutes estimate for post-publish stages.

Inspects presence of upload_state, feedback, experiment baseline/decision,
and related artifacts. Ranks incomplete post-publish / experiment stages
by midpoint estimates from docs/labor_reduction_map.md and recommends the
matching priority tool.

Soft only: no invented metrics, baselines, or video IDs; no writes; no API;
no secrets. Advances post-publish readiness (compounding once a real private
video id exists). Complements packet_labor_estimate.py (pre-upload) and
post_publish_priority_actions.py.
Primary remaining gate remains OAuth secrets while STALL_OAUTH_IDLE.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Soft midpoints from labor_reduction_map.md (post-publish related only).
STAGE_MINUTES = {
    "post-publish": 5.5,
    "experiment": 5.0,
}

STAGE_TOOLS = {
    "post-publish": "python3 tools/post_publish_priority_actions.py",
    "experiment": "python3 tools/experiment_priority_actions.py",
}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Soft remaining human-minutes estimate for post-publish stages (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    def has(name: str) -> bool:
        return (packet / name).is_file()

    incomplete: list[tuple[float, str, str]] = []

    # Upload state / video id
    upload_path = packet / "upload_state.json"
    has_video_id = False
    if upload_path.is_file():
        try:
            data = json.loads(upload_path.read_text(encoding="utf-8"))
            vid = str(data.get("provider_video_id") or "").strip()
            has_video_id = bool(vid)
        except Exception:
            pass

    if not has_video_id:
        incomplete.append((STAGE_MINUTES["post-publish"], "post-publish", "no private provider_video_id in upload_state.json yet (OAuth gate)"))
    else:
        # Feedback / observation window signals
        if not has("feedback_state.json") and not has("feedback_review.md"):
            incomplete.append((3.0, "post-publish", "feedback collection / review not yet present"))
        # Experiment artifacts
        if not has("experiment_baseline.json") and not has("experiment_decision.json"):
            incomplete.append((STAGE_MINUTES["experiment"], "experiment", "baseline or decision not recorded (do not invent)"))
        elif not has("experiment_decision.json"):
            incomplete.append((3.0, "experiment", "decision pending after comparison"))

    # Always note the system gate while idle
    if not has_video_id:
        incomplete.append((10.0, "oauth", "STALL_OAUTH_IDLE: three secrets + one dispatch still required"))

    incomplete.sort(key=lambda x: -x[0])
    total = sum(m for m, _, _ in incomplete if m < 20)  # exclude pure one-time if mixed

    print("POST-PUBLISH LABOR ESTIMATE (soft midpoints; no invented metrics or IDs)")
    print(f"Packet: {packet}")
    print("Estimates remaining recurring human minutes on post-publish / experiment path.")
    print("Numbers are soft midpoints from labor_reduction_map.md only.")
    print("=" * 76)
    print()
    print(f"Approximate remaining post-publish minutes (sum of incomplete midpoints): ~{total:.1f}")
    print()
    print("## RANKED INCOMPLETE POST STAGES (highest minutes first)")
    for i, (mins, stage, reason) in enumerate(incomplete[:6], 1):
        tool = STAGE_TOOLS.get(stage, "python3 tools/post_publish_one_stop_guide.py")
        print(f"{i}. {stage} (~{mins:.1f} min) — {reason}")
        print(f"   next: {tool} {packet}")
    print()
    print("## NOTES")
    print("- Soft estimates only. Actual time varies; requires real private video id first.")
    print("- Use post_publish_priority_actions.py and experiment_priority_actions.py for ranked actions.")
    print("- Primary remaining human gate: python3 tools/oauth_complete_guide.py")
    print("- After id appears: python3 tools/post_publish_path_ready.py then after_upload_steps.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
