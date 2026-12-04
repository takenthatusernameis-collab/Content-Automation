# NEXT

Active lock: STALL_OAUTH_IDLE — human OAuth step only. Do not poll, inspect, or attempt to auto-create OAuth secrets.

Primary next action (human only): Set the three YouTube OAuth secrets and dispatch once.

```bash
python3 tools/oauth_complete_guide.py
# or
python3 tools/human_starter.py
```

Then:
```bash
gh secret set YOUTUBE_CLIENT_ID --repo takenthatusernameis-collab/Content-Automation
gh secret set YOUTUBE_CLIENT_SECRET --repo takenthatusernameis-collab/Content-Automation
gh secret set YOUTUBE_REFRESH_TOKEN --repo takenthatusernameis-collab/Content-Automation
gh workflow dispatch youtube-production.yml --repo takenthatusernameis-collab/Content-Automation -f execute=true -f collect_feedback=false
```

Do not poll secrets. Do not rematerialize media if already present. Do not scaffold Q2.

After private video id appears: `python3 tools/post_publish_path_ready.py` then follow docs/q1_post_publish_prep.md and tools/after_upload_steps.py.

For agents: Prefer small reusable unblocked improvements that reduce human minutes in docs/labor_reduction_map.md or improve reliability (e.g. saturation_guard.py now flags status-tool banner polishes; priority_review_summary.py now available with critical-path OAuth banner; status_one_pager.py now available with critical-path OAuth banner; status_report.py now available with critical-path OAuth banner; prioritized_spotcheck.py now available with critical-path OAuth banner; review_dashboard.py now available with critical-path OAuth banner; human_review_priority.py now available; script_expand_spotcheck_assistant.py now available; spotcheck_suite.py now includes script_expand and format_structure (17 stages); format_structure_spotcheck.py now available for Hook/Payoff/CTA/beats presence; timeline_spotcheck_assistant.py now available; media_qa_spotcheck_assistant.py now available; assembly_spotcheck_assistant.py now available; vo_spotcheck_assistant.py now available; assets_spotcheck_assistant.py now available; packet_completeness_assistant.py now available; quality_spotcheck_assistant.py now available; research_spotcheck_assistant.py now available; experiment_spotcheck_assistant.py now available; studio_pin_end_screen_spotcheck_assistant.py now available; idea_spotcheck_assistant.py now available; metadata_spotcheck_assistant.py now available; script_spotcheck_assistant.py now available; thumbnail_spotcheck_assistant.py now available; caption_spotcheck_assistant.py now available; production_path_integrity_check.py now enforced in selftest.yml alongside post_publish_integrity_check.py, human_guidance_integrity_check.py, run_number_consistency_check.py and tracking_integrity_check.py). Always verify actual file contents after claimed edits (not just docs or commit messages). Minimize pure inspection runs and status-tool banner polish while STALL_OAUTH_IDLE persists. Recent: format_structure_spotcheck.py + suite update available; labor_estimates.py now dynamically refreshes midpoints from the labor map; top_labor_action_advisor.py now available as a packet-aware advisor for top script labor stages with soft flags; recurring_labor_summary.py now available as a one-command identifier of the top-3 recurring remaining-minutes stages; highest_labor_stage.py now available as a one-command identifier of the highest remaining-minutes stage; unblocked_priority.py now available as a one-command prioritizer for local gaps; Primary human guidance now uses current stall figures and points to stall_duration.py; Saturation guard now detects banner polishes on status/review tools; Priority review summary now surfaces system next action banner; Status one-pager now surfaces system next action banner; Status report now surfaces system next action banner; Prioritized spotcheck now surfaces system next action banner; Review dashboard now surfaces system next action banner; Prioritized spotcheck reduces review scan + invocation minutes; Review dashboard reduces review decision + invocation minutes; Human review priority estimator reduces review-planning decision minutes; Script expand spot-check assistant reduces script final / expand review minutes; Timeline spot-check assistant reduces timeline / assembly planning review minutes; Media QA spot-check assistant reduces media QA review minutes; Assembly spot-check assistant reduces assembly readiness minutes; VO spot-check assistant reduces narration minutes; assets spot-check assistant reduces cards/visuals minutes; packet completeness assistant reduces readiness minutes; quality spot-check assistant reduces script originality minutes; research spot-check assistant reduces verification minutes; experiment spot-check assistant reduces decide review minutes; spotcheck suite (17 stages) reduces multi-stage review invocation minutes; studio pin / end-screen spot-check assistant reduces review minutes; idea spot-check assistant reduces review minutes; metadata spot-check assistant reduces review minutes; script spot-check assistant reduces review minutes; thumbnail spot-check assistant reduces review minutes; caption spot-check assistant reduces review minutes; production path integrity now runs on every CI push/PR; post-publish integrity now runs on every CI push/PR; human guidance integrity now runs on every CI push/PR; run-number consistency runs on every CI; tracking integrity runs on every CI; labor_estimate.py includes suggested next local step + command; priority_review_summary.py includes that next step + cumulative high-signal minutes; status_one_pager.py available for concise status.

See docs/HUMAN_PRIORITY.md and tools/human_next_action.py.

Older next actions live in `docs/next_archive.md`.
