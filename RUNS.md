# RUNS

## Run 1455 — 2026-12-18T11:20:00Z
- Objective: Reduce future drift in labor estimates by making portfolio_labor_summary.py use the shared estimate_remaining() instead of a parallel flag-to-minutes mapping.
- Action: Updated tools/portfolio_labor_summary.py to import and call estimate_remaining(packet), sum the remaining minutes, and display top stages. Added missing_qa and missing_post_publish_state to lightweight flags. Soft only; no invented content.
- Result: Portfolio overview now produces consistent remaining-minute totals and prioritization with unified_labor_action_plan and stage plans. Small compounding reliability gain for multi-packet planning. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~53 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Local py_compile + execution against dummy packets produced correct shared-estimate totals (e.g. ~55.5 min for incomplete sample with top stages listed) and flags. File pushed to main; contents confirmed.
- Discovery: Parallel mapping in portfolio had risk of drifting from the shared midpoints in labor_estimates.py; unifying them prevents that class of inconsistency.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Always verify code after claimed enhancements.

## Run 1454 — 2026-12-18T10:20:00Z
- Objective: Restore reliability of the labor-estimation subsystem after discovering tools/labor_estimates.py was a pure stub (PLACEHOLDER_WILL_REPLACE), which broke imports in portfolio_labor_summary.py, unified_labor_action_plan.py, packet_stage_next.py, and human_review_priority.py.
- Action: Replaced the stub with a complete implementation of get_action_plan_stage_minutes(), estimate_remaining(), and recommended_command(). Midpoints taken from current docs/labor_reduction_map.md; remaining minutes driven by soft file-presence checks. Special-cases script stage to script_stage_next.py. Soft only; no invented content.
- Result: All dependent tools now run cleanly. Local verification on sample packets produced correct prioritized remaining-minute lists and copy-paste next commands. Reliability of recent labor-reduction work restored. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~53 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Local py_compile + execution of portfolio_labor_summary, unified_labor_action_plan, packet_stage_next, human_review_priority on videos/sample-001-... all succeeded with sensible output. File pushed to main; contents re-fetched and confirmed complete (no stub).
- Discovery: Recurring stub pattern (flagged in NEXT_RUN_PROMPT and FAILURES) had silently broken the shared estimates module that multiple recent runs depended on. Always verify actual code after claimed enhancements.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Always verify code after claimed enhancements.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
