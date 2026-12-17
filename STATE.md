# STATE

2026-12-17T10:15:00Z (Run 1451)

After Run 1450. Added tools/qa_labor_action_plan.py + tools/qa_labor_action_plan_contract.py as a new unblocked capability for the media QA / readiness stage (est. 2-5 min). It invokes media_qa.py, extracts FAIL checks, and surfaces prioritized soft actions + recommended next commands for VO, cards, export. Soft only; no invented media. Updated docs/labor_reduction_map.md with the new stage. Updated unified_labor_action_plan.py STAGE_MINUTES to include qa (~3.5 min) so the aggregator weights it. STALL_OAUTH_IDLE continues (~53 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-17T09:20:00Z (Run 1450)

After Run 1449. Added tools/idea_labor_action_plan.py + tools/idea_labor_action_plan_contract.py as a new unblocked capability for the idea / topic selection stage (est. 2-5 min). It flags missing idea.md or incomplete/short fields (topic/problem/mechanism etc.) and surfaces concrete next commands (next_topic, apply_idea, idea_spotcheck, research plan). Soft only; no invented content. Updated docs/labor_reduction_map.md with the new stage. Updated unified_labor_action_plan.py STAGE_MINUTES to include idea (~3.5 min) so the aggregator weights it. STALL_OAUTH_IDLE continues (~53 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-17T07:20:00Z (Run 1449)

After Run 1448. Updated tools/unified_labor_action_plan.py STAGE_MINUTES to include post_publish (~5.5 min midpoint from 3-8) and improved stage_key normalization so "post publish" matches. Updated docs/labor_reduction_map.md to note the weighting. Soft only; no invented content, no secrets, no dispatch. Makes the aggregator correctly prioritize the post-publish stage once a private video id exists. STALL_OAUTH_IDLE continues (~53 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
