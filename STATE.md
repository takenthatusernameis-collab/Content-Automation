# STATE

2026-12-17T07:13:00Z (Run 1448)

After Run 1447. Added tools/post_publish_labor_action_plan.py + tools/post_publish_labor_action_plan_contract.py as a new unblocked capability for the post-publish / feedback stage (est. 3-8 min once a private video id exists). It flags missing upload_state.json / feedback_state.json, absent provider_video_id, and surfaces concrete next commands (after_upload_steps, post_publish_path_ready, experiment starters). Soft only; no invented metrics or ids. Updated labor_reduction_map.md with the new stage. STALL_OAUTH_IDLE continues (~53 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-16T12:20:00Z (Run 1447)

After Run 1446. Added tools/research_labor_action_plan.py + tools/research_labor_action_plan_contract.py as a new unblocked capability for the research/claim-sourcing stage (4-8 min). It flags missing research.md/sources.md, unfilled Source columns, and surfaces concrete next commands (package starter, claim table, claim_scan). Soft only; no invented sources. Updated labor_reduction_map.md with the new stage. Updated unified_labor_action_plan.py STAGE_MINUTES to include research (~6 min) so the aggregator weights it. STALL_OAUTH_IDLE continues (~52 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-16T09:18:00Z (Run 1446)

After Run 1445. Enhanced tools/unified_labor_action_plan.py to compute and print a soft estimated total remaining minutes from stages that raised flags (sum of midpoints). Updated contract to lock the new ## ESTIMATED REMAINING MINUTES section. Soft only; no invented content, no secrets polled, no dispatch. Further reduces decision/prioritization labor by providing a single remaining-effort number alongside the prioritized list. STALL_OAUTH_IDLE continues (~52 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
