#!/usr/bin/env python3
"""One-stop soft guide for the post-publish / feedback / experiment path.

Extracts existing upload and feedback state, prints a copy-paste readiness
checklist with guiding questions for observation window, baseline setup,
and decision notes. Soft only; no invented IDs, metrics, or writes, no API,
no secrets.

Reduces sequential tool runs and decision labor on the post-publish stage
(3–8 min once an id exists) that feeds the experiment and optimization loop
by delivering a complete starting package. Complements post_publish_full_check.py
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
        description="One-stop soft guide for post-publish readiness and first experiment (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("POST-PUBLISH ONE-STOP GUIDE (soft; copy-paste ready; no invented IDs or metrics)")
    print(f"Packet: {packet}")
    print("Combines existing state + readiness checklist + guiding questions + next commands.")
    print("Reduces sequential runs on the post-publish stage that feeds experiment and optimization.")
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

    print("## EXTRACTED STATE")
    print(f"- Upload state: {u_status}")
    print(f"- Provider video id: {video_id or '(absent — do not invent)'}")
    print(f"- Privacy: {privacy or '(absent)'}")
    print(f"- Feedback state: {f_status}")
    print(f"- Collected/status: {collected or '(absent)'}")
    print()

    print("## POST-PUBLISH READINESS CHECKLIST (paste into notes; fill only with real observations)")
    print()
    print("# Post-publish notes")
    print()
    print("## 1. Confirm real video id")
    print(f"- Current id: {video_id or '[absent — complete OAuth + execute=true dispatch first]'}")
    print("  Guiding questions (answer only after real id appears):")
    print("  - Is this the private video id from the Actions log / upload_state.json?")
    print("  - Has privacy remained private until the observation window closes?")
    print()
    print("## 2. Observation window")
    print("- Window status: [record start date after publish; require >=10 days including Analytics lag]")
    print("  Guiding questions:")
    print("  - What is the documented publish timestamp?")
    print("  - Has the full observation window (7 calendar + 3 lag) elapsed?")
    print("  - Do not collect or invent metrics before the window is due.")
    print()
    print("## 3. Feedback collection")
    print("- Collected: [yes/no after real dispatch with collect_feedback=true]")
    print("  Guiding questions:")
    print("  - Did the workflow produce a real feedback_state.json?")
    print("  - Are the metrics sourced from YouTube Studio / Analytics, not estimated?")
    print()
    print("## 4. Experiment baseline (first learning loop)")
    print("- Hypothesis variable: [one of hook / example_density / ... from allowed changes]")
    print("- Numeric baseline: [real number from documented source; leave null until observed]")
    print("- Source: [exact Studio path or export date; no placeholders]")
    print("  Guiding questions:")
    print("  - Which single variable will be tested against the mechanism in idea.md?")
    print("  - What real average-view-duration or primary metric will be recorded?")
    print("  - Where is the documented source that experiment_loop.py will accept?")
    print()
    print("## 5. Decision notes (after comparison)")
    print("- Outcome: [keep / discard / retest — only after real comparison]")
    print("- Reason: [documented evidence, not assumption]")
    print()

    print("## SOFT READINESS HINTS")
    print("- Do not invent a provider_video_id, metrics, or baseline.")
    print("- Primary remaining step is still the human OAuth while STALL_OAUTH_IDLE.")
    print("- After real id + window due: follow docs/q1_post_publish_prep.md.")
    print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- full check: python3 tools/post_publish_full_check.py {p}")
    print(f"- labor plan: python3 tools/post_publish_labor_action_plan.py {p}")
    print(f"- after upload steps: python3 tools/after_upload_steps.py {p}")
    print(f"- path ready: python3 tools/post_publish_path_ready.py")
    print(f"- baseline skeleton: python3 tools/experiment_baseline_starter.py {p}")
    print(f"- or single next: python3 tools/next_best_action.py {p}")
    print()
    print("Fill the checklist only with real observations after a genuine video id exists.")
    print("Do not invent content or metrics. Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
