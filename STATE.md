# STATE

2026-12-17T07:20:00Z (Run 1449)

After Run 1448. Updated tools/unified_labor_action_plan.py STAGE_MINUTES to include post_publish (~5.5 min midpoint from 3-8) and improved stage_key normalization so "post publish" matches. Updated docs/labor_reduction_map.md to note the weighting. Soft only; no invented content, no secrets, no dispatch. Makes the aggregator correctly prioritize the post-publish stage once a private video id exists. STALL_OAUTH_IDLE continues (~53 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-17T07:13:00Z (Run 1448)

After Run 1447. Added tools/post_publish_labor_action_plan.py + tools/post_publish_labor_action_plan_contract.py as a new unblocked capability for the post-publish / feedback stage (est. 3-8 min once a private video id exists). It flags missing upload_state.json / feedback_state.json, absent provider_video_id, and surfaces concrete next commands (after_upload_steps, post_publish_path_ready, experiment starters). Soft only; no invented metrics or ids. Updated labor_reduction_map.md with the new stage. STALL_OAUTH_IDLE continues (~53 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-16T12:20:00Z (Run 1447)

After Run 1446. Added tools/research_labor_action_plan.py + tools/research_labor_action_plan_contract.py as a new unblocked capability for the research/claim-sourcing stage (4-8 min). It flags missing research.md/sources.md, unfilled Source columns, and surfaces concrete next commands (package starter, claim table, claim_scan). Soft only; no invented sources. Updated labor_reduction_map.md with the new stage. Updated unified_labor_action_plan.py STAGE_MINUTES to include research (~6 min) so the aggregator weights it. STALL_OAUTH_IDLE continues (~52 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
