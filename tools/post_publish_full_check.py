#!/usr/bin/env python3
"""Soft combined post-publish check: extraction, presence/status flags, next actions.

Extracts provider_video_id, privacy from upload_state.json, collection status from feedback_state.json.
Flags missing_upload_state/no_provider_video_id/privacy_not_private/missing_feedback_state/feedback_not_collected;
summarizes, and prints recommended next tools.
Soft only; no invented content, no writes, no API calls, no secrets.
Reduces post-publish / feedback inspection labor (3–8 min once id exists) that feeds the experiment and optimization path.
Complements post_publish_labor_action_plan.py and after_upload_steps.py.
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
        description="Soft combined post-publish check: extraction, presence/status flags, next actions (no invent)"
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("POST-PUBLISH FULL CHECK (soft; extraction + presence/status flags + next actions)")
    print(f"Packet: {packet}")
    print("Combines upload_state/feedback_state extraction, video id/privacy/collection flags, summary, and next-tool recommendations.")
    print("Complements post_publish_labor_action_plan.py and after_upload_steps.py. Use after private upload or for readiness.")
    print("=" * 76)
    print()

    upload_path = packet / "upload_state.json"
    feedback_path = packet / "feedback_state.json"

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

    print("## EXTRACTED SUMMARY")
    print(f"- Upload state: {u_status}")
    print(f"- Provider video id: {video_id or '(absent)'}")
    print(f"- Privacy: {privacy or '(absent)'}")
    print(f"- Feedback state: {f_status}")
    print(f"- Collected/status: {collected or '(absent)'}")
    print()

    flags = []
    if u_status == "missing":
        flags.append("missing_upload_state")
    elif u_status != "ok":
        flags.append(f"upload_{u_status.replace(' ', '_')}")
    if not video_id:
        flags.append("no_provider_video_id")
    if privacy and str(privacy).lower() != "private":
        flags.append("privacy_not_private")
    if f_status == "missing":
        flags.append("missing_feedback_state")
    elif f_status != "ok":
        flags.append(f"feedback_{f_status.replace(' ', '_')}")
    if feedback and not collected:
        flags.append("feedback_not_collected")

    print("## FLAGS")
    if flags:
        for f in flags:
            print(f"- {f}")
    else:
        print("- No strong presence/status flags")
    print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- labor plan: python3 tools/post_publish_labor_action_plan.py {p}")
    print(f"- after upload steps: python3 tools/after_upload_steps.py {p}")
    print(f"- path ready: python3 tools/post_publish_path_ready.py")
    if not video_id:
        print("- complete human OAuth + execute=true dispatch first. Do not invent an id.")
    if video_id and not collected:
        print("- after real id + >=10-day window, dispatch collect_feedback=true. Do not invent metrics.")
    print("- re-run this after changes")
    print()
    print("Human verifies observation window and real metrics. Do not invent video ids or feedback data.")
    print("Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
