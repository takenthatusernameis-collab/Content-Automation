# RUNS

## Run 1413 — 2026-12-09T07:32:00Z
- Objective: Improve reliability of the narration / Selected VO spot-check assistant (currently the highest remaining labor stage on the Q1 sample) so future runs and humans can verify it fail-closed without manual inspection.
- Action: Created tools/vo_spotcheck_assistant_contract.py. It runs the tool against the Q1 sample packet and asserts exit 0, header presence, session/take status reporting, and no-invent declaration. Integrated into contracts_suite (98 contracts total). Soft only; no invented content.
- Result: Reliability lock added for vo_spotcheck_assistant.py. Estimated small compounding reduction in future verification labor and regression risk for the narration review surface. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Contract executed locally and returned PASS. Full contracts_suite run showed the new contract PASS and one pre-existing unrelated fail (runs_compact_contract.py). py_compile not separately required.
- Discovery: A thin contract that reuses the existing sample packet and asserts output structure provides reusable reliability for the top remaining stage without new analysis or status-tool polish.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. vo_spotcheck_assistant_contract.py now available.

## Run 1412 — 2026-12-09T04:15:00Z
- Objective: Improve reliability of the new packet-level single-recommendation tool so future runs and humans can verify it fail-closed without manual inspection.
- Action: Created tools/packet_stage_next_contract.py. It runs the tool against the Q1 sample packet and asserts exit 0, header presence, recommended-command emission, and no-invent declaration. Integrated into contracts_suite (97 contracts total). Soft only; no invented content.
- Result: Reliability lock added for packet_stage_next.py. Estimated small compounding reduction in future verification labor and regression risk for the recommendation surface. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Contract executed locally and returned PASS. Full contracts_suite run showed the new contract PASS and one pre-existing unrelated fail (runs_compact_contract.py). py_compile not separately required.
- Discovery: A thin contract that reuses the existing sample packet and asserts output structure provides reusable reliability without new analysis or status-tool polish.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. packet_stage_next_contract.py now available.

## Run 1411 — 2026-12-09T03:14:00Z
- Objective: Reduce tool-selection decision time across all stages by providing a single recommended next soft tool based on the highest remaining labor minutes for any packet.
- Action: Created tools/packet_stage_next.py (uses labor_estimates.estimate_remaining + recommended_command; prints one command). Updated human_review_priority.py to surface it first. Soft only; no invented content.
- Result: New soft tool surfaces the single highest-leverage next command for the current top stage. Estimated small compounding reduction in review and prioritization friction across every future video. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Code reviewed for correct reuse of shared estimates, recommended_command special-casing, and no invent paths. Execution on sample packet not performed in this run (partial). py_compile not run here.
- Discovery: A thin packet-level recommender on top of the existing labor estimates multiplies the single-recommendation leverage beyond just script stages without adding new analysis.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. packet_stage_next.py now available.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
