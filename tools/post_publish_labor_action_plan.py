#!/usr/bin/env python3
"""Print a prioritized action plan for the post-publish / feedback stage.

Checks for upload_state.json (provider_video_id), feedback_state.json,
and related observation-window signals in a packet (does not invent).
Surfaces soft flags for missing files, absent video id, or incomplete
post-upload prep and recommends concrete next commands.
Soft informational only; advances readiness for after the first private id.

Reduces recurring human minutes on post-publish setup (est. 3-8 min once id exists)
by replacing free-form file inspection with a prioritized plan.
Does not call YouTube, does not encode, does not write files, does not poll secrets.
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
        description="Prioritized soft action plan for post-publish / feedback stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("POST-PUBLISH LABOR ACTION PLAN (soft prioritized flags + actions; after private video id)")
    print(f"Packet: {packet}")
    print("Sources: upload_state.json, feedback_state.json (if present)")
    print("Soft only; no invent, no write, no secrets, no dispatch.")
    print("Hard gates remain: real provider_video_id + observation window before collect_feedback.")
    print("=" * 76)
    print()

    flags = []
    priority_items = []

    upload_path = packet / "upload_state.json"
    feedback_path = packet / "feedback_state.json"

    upload, u_status = _load_json(upload_path)
    print(f"Upload state: {upload_path.name} ({u_status})")
    video_id = None
    if upload is None:
        if u_status == "missing":
            flags.append("missing_upload_state")
            priority_items.append((3, "missing_upload", "No upload_state.json (expected after successful private upload)"))
            print("  (no upload_state.json; primary path still blocked on OAuth)")
        else:
            flags.append(f"upload_{u_status.replace(' ', '_')}")
            priority_items.append((2, "upload_invalid", f"Upload state {u_status}"))
    else:
        video_id = upload.get("provider_video_id") or upload.get("video_id")
        privacy = upload.get("privacy") or upload.get("privacyStatus")
        print(f"  provider_video_id: {video_id or '(absent)'}")
        print(f"  privacy: {privacy or '(absent)'}")
        if not video_id:
            flags.append("no_provider_video_id")
            priority_items.append((3, "no_id", "upload_state.json present but no provider_video_id"))
        elif privacy and str(privacy).lower() != "private":
            flags.append("privacy_not_private")
            priority_items.append((2, "privacy_bad", f"privacy is '{privacy}' (expected private for first upload)"))

    print()
    feedback, f_status = _load_json(feedback_path)
    print(f"Feedback state: {feedback_path.name} ({f_status})")
    if feedback is None:
        if f_status == "missing":
            flags.append("missing_feedback_state")
            priority_items.append((2, "missing_feedback", "No feedback_state.json (collect only after window due)"))
            print("  (no feedback_state.json; do not invent metrics)")
        else:
            flags.append(f"feedback_{f_status.replace(' ', '_')}")
            priority_items.append((2, "feedback_invalid", f"Feedback state {f_status}"))
    else:
        collected = feedback.get("collected") or feedback.get("status")
        print(f"  collected/status: {collected or '(absent)'}")
        if not collected:
            flags.append("feedback_not_collected")
            priority_items.append((1, "not_collected", "feedback_state.json present but collection not marked"))

    flag_str = ", ".join(flags) if flags else "none"
    print()
    print(f"Soft flags: {flag_str}")
    print()

    print("## PRIORITIZED ACTIONS (highest priority first; soft only)")
    if priority_items:
        priority_items.sort(key=lambda x: -x[0])
        for prio, kind, desc in priority_items[:6]:
            print(f"- {desc}")
            if kind == "missing_upload" or kind == "no_id":
                print("  Action: complete human OAuth + execute=true dispatch first. Do not invent an id.")
            elif kind == "missing_feedback":
                print("  Action: after real id + >=10-day window, dispatch collect_feedback=true. Do not invent metrics.")
            elif kind == "privacy_bad":
                print("  Action: confirm privacy stayed private; re-check upload_state after any change.")
            else:
                print("  Action: correct the flagged field without inventing provider data.")
    else:
        print("- No strong soft flags. Confirm observation window before any feedback collect.")
    print()

    print("## RECOMMENDED NEXT (copy-paste ready)")
    p = str(packet)
    print(f"- post-upload sequence: python3 tools/after_upload_steps.py {p}")
    print(f"- path ready check: python3 tools/post_publish_path_ready.py")
    print(f"- experiment prep: python3 tools/experiment_baseline_starter.py {p}")
    print()
    print("These targets reduce free-form post-publish inspection time.")
    print("Soft only; human still verifies. Do not invent video ids or metrics.")
    print("Primary remaining step remains human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
