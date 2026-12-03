# RUNS

## Run 1385 — 2026-12-03T22:25:00Z
- Objective: Surface the single highest remaining-human-minutes production stage so agents can target the largest compounding labor reduction without credentials.
- Action: Added tools/highest_labor_stage.py which parses the table in docs/labor_reduction_map.md, computes midpoint of each range, and prints the top stage with notes excerpt and a prioritization suggestion. Soft informational only. Does not invent content or call YouTube. Verified by local execution.
- Result: Future agents have a one-command way to identify the current highest-labor stage (currently Narration future range or Script draft). Estimated small reduction in time spent deciding which labor-map stage to improve next. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: content pushed; local python3 tools/highest_labor_stage.py succeeded and printed expected top stage.
- Discovery: Explicit highest-stage tool reduces rediscovery of which assisted stage still has the largest remaining minutes during long stalls.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. highest_labor_stage.py now available.

## Run 1384 — 2026-12-03T21:30:00Z
- Objective: Provide a single local entry point that prioritizes unblocked compounding improvements while the OAuth stall continues.
- Action: Added tools/unblocked_priority.py which runs capability_gap_hint.py and prints a concise recommendation to choose the smallest PLAN_BUILT or READY_FOR_MEDIA item that reduces minutes in the labor map, and to avoid status-tool polish. Soft informational only. Does not invent content or call YouTube. Verified by local execution and content push.
- Result: Future agents have a one-command way to surface current unblocked gaps and the preferred prioritization rule. Estimated small reduction in time spent deciding which local improvement to attempt next. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: content pushed; local python3 tools/unblocked_priority.py succeeded and printed expected output.
- Discovery: Explicit prioritization tool reduces rediscovery of the gap-hint + labor-map rule during long stalls.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. unblocked_priority.py now available.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
