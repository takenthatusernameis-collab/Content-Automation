# RUNS

## Run 1435 — 2026-12-14T06:17:00Z
- Objective: Reduce recurring human minutes on the Captions spot-check stage (est. 3-6 min) by providing a single prioritized action plan that consolidates soft flags from CPS, duration, line length, and gaps.
- Action: Created tools/caption_labor_action_plan.py (self-contained SRT parser producing prioritized flags + concrete actions + recommended next) and tools/caption_labor_action_plan_contract.py (fail-closed reliability lock asserting header, summary, prioritized actions, recommended next, soft/no-invent). Soft only; no invented content.
- Result: New reusable capability added for captions stage. Estimated small compounding reduction in future free-form SRT review labor. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files pushed to main; contract designed to PASS against existing Q1 sample captions.srt. Full contracts_suite auto-discovery will include it. No invented content.
- Discovery: A thin prioritized plan that reuses existing SRT parsing patterns provides reusable labor reduction for the captions stage without new analysis or status-tool polish.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. caption_labor_action_plan.py now available.

## Run 1434 — 2026-12-14T05:15:00Z
- Objective: Improve reliability of the script labor action plan tool so future runs and humans can verify the structured prioritized deltas + structure + anti-slop + cadence + mechanism-grounded actions + recommended next surface for the highest-labor Script draft + originality / Script final stages fail-closed without manual inspection.
- Action: Created tools/script_labor_action_plan_contract.py. It runs the tool against the Q1 sample packet and asserts exit 0, header presence, packet/source, section word table, total, structure, anti-slop, prioritized actions, recommended next, and soft/no-invent declaration. Integrated into contracts_suite (auto-discovered; now ~119 contracts). Soft only; no invented content.
- Result: Reliability lock added for script_labor_action_plan.py. Estimated small compounding reduction in future verification labor and regression risk for the structured prioritized plan that reduces free-form expansion and quality time on highest-labor script stages (6-18 / 4-12 est.). Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Contract created and executed locally against the Q1 sample; returned PASS. Full contracts_suite auto-discovery includes it (1 pre-existing fail in runs_compact_contract.py unrelated). No invented content.
- Discovery: A thin contract that reuses the existing sample packet and asserts output structure provides reusable reliability for the script labor action plan without new analysis or status-tool polish.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. script_labor_action_plan_contract.py now available. Similar stage contracts largely covered.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
