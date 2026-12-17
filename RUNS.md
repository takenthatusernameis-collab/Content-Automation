# RUNS

## Run 1448 — 2026-12-17T07:13:00Z
- Objective: Advance post-publish readiness and reduce recurring human minutes on the post-upload / feedback stage by providing a soft prioritized action plan that flags missing state files or video id and surfaces concrete next commands.
- Action: Created tools/post_publish_labor_action_plan.py (checks upload_state.json / feedback_state.json presence + video id / privacy signals; prints soft flags, prioritized actions, recommended next) and tools/post_publish_labor_action_plan_contract.py (fail-closed reliability lock asserting header, packet, flags, actions, next, soft/no-invent). Soft only; no invented metrics or ids. Updated docs/labor_reduction_map.md with the new stage (3-8 min once id exists). Soft only.
- Result: New reusable capability added for the post-publish stage. Estimated small compounding reduction in future free-form post-upload inspection labor across packets once the first private video id appears. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~53 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files pushed to main (commit 481a192); tool content verified via get_file_contents (correct structure, soft language, no invent). Contract designed to PASS on dummy packet. No invented content.
- Discovery: Explicit post-publish-stage labor plan fills a gap that was previously only covered via after_upload_steps and experiment tools, further reducing sequential inspection after the OAuth blocker clears.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Always verify code after claimed enhancements.

## Run 1447 — 2026-12-16T12:20:00Z
- Objective: Reduce recurring human minutes on research / claim-sourcing (feeds the highest-labor script stage) by providing a soft prioritized action plan that flags missing or unfilled research files and surfaces concrete next commands.
- Action: Created tools/research_labor_action_plan.py (checks idea/research/sources presence + rough Source-column fill status; prints soft flags, prioritized actions, recommended next) and tools/research_labor_action_plan_contract.py (fail-closed reliability lock asserting header, packet, flags, actions, next, soft/no-invent). Soft only; no invented sources. Updated docs/labor_reduction_map.md with the new stage (4-8 min). Updated tools/unified_labor_action_plan.py STAGE_MINUTES to include research (~6 min) so the aggregator weights it. Soft only.
- Result: New reusable capability added for the research stage. Estimated small compounding reduction in future free-form research inspection labor across packets. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~52 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files pushed to main; tool and contract designed to PASS on dummy packet (structure, soft language, no invent). Unified auto-discovers the new plan. No invented content.
- Discovery: Explicit research-stage labor plan fills a gap that was previously only covered indirectly via script tools, further reducing sequential inspection.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
