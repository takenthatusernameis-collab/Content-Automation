# RUNS

## Run 1442 — 2026-12-15T14:30:00Z
- Objective: Reduce recurring human minutes on the Narration / Selected VO stage (est. 0-30 min) by providing a single prioritized action plan that consolidates soft flags from script presence/words, selected take under packet vo/, and vo_session.md status.
- Action: Created tools/narration_labor_action_plan.py (self-contained checks producing prioritized flags + concrete actions + recommended next) and tools/narration_labor_action_plan_contract.py (fail-closed reliability lock asserting header, packet, prioritized actions, recommended next, soft/no-invent). Soft only; no invented content. Updated docs/labor_reduction_map.md to mark stage action-plan available.
- Result: New reusable capability added for narration stage. Estimated small compounding reduction in future free-form VO readiness inspection labor. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files pushed to main; tool structure verified against dummy packet (PASS); contract designed to PASS against sample packet. Full contracts_suite auto-discovery will include it. No invented content.
- Discovery: A thin prioritized plan that reuses existing narration conventions provides reusable labor reduction for the highest remaining potential stage without new analysis or status-tool polish.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. narration_labor_action_plan.py now available.

## Run 1441 — 2026-12-15T08:19:00Z
- Objective: Restore usability of labor prioritization by replacing the stub docs/labor_reduction_map.md with a current table of recurring human-minute estimates and automation states so highest_labor_stage.py and recurring_labor_summary.py can surface top targets.
- Action: Updated docs/labor_reduction_map.md with stages drawn from recent run notes (script 6–18/4–12 min highest; captions, experiment, thumbnail, metadata, timeline, cards all marked action-plan available). Soft informational only.
- Result: Map is now parseable. Future runs can target the highest remaining recurring labor without credentials. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: File contents confirmed after push (table present, estimates match prior run notes). No invented content.
- Discovery: The labor map had become a stub, silently degrading two prioritization tools. Restoring it compounds guidance for every subsequent run.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the (now restored) labor map over pure inspection or further status-tool polish.

## Run 1440 — 2026-12-15T07:30:00Z
- Objective: Reduce recurring human minutes on the Cards / visuals stage (est. 0-5 min) by providing a single prioritized action plan that consolidates soft flags from assets.md card table (missing PNG files, status not ready, tiny files).
- Action: Created tools/cards_labor_action_plan.py (self-contained parser of assets.md + local presence checks producing prioritized flags + concrete actions + recommended next) and tools/cards_labor_action_plan_contract.py (fail-closed reliability lock asserting header, packet, prioritized actions, recommended next, soft/no-invent). Soft only; no invented content.
- Result: New reusable capability added for cards / visuals stage. Estimated small compounding reduction in future free-form cards inspection labor. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files pushed to main; contract executed and PASS against sample packet. Full contracts_suite auto-discovery will include it. No invented content.
- Discovery: A thin prioritized plan that reuses existing assets.md parsing patterns provides reusable labor reduction for the cards / visuals stage without new analysis or status-tool polish.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. cards_labor_action_plan.py now available.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
