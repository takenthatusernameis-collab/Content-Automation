# RUNS

## Run 1388 — 2026-12-04T04:15:00Z
- Objective: Improve reliability of labor-targeting advice so agents can always see the current highest recurring stages without hard-coded lists that can drift.
- Action: Enhanced tools/top_labor_action_advisor.py to dynamically parse docs/labor_reduction_map.md (exclude one-time OAuth row), compute midpoints, and print the top 3 stages with matching tool suggestions. Also prefers draft.md over script.md for packet analysis and soft flags. Soft informational only. Does not invent content or call YouTube. Verified by local execution.
- Result: Future agents have a more accurate one-command advisor that stays in sync with the labor map. Estimated small reduction in rediscovery / decision time when choosing which stage to improve next. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: content pushed; local python3 tools/top_labor_action_advisor.py succeeded and printed dynamic top stages (Narration future, Script draft, Script final) matching the map.
- Discovery: Dynamic parsing prevents the advisor from going stale if the labor map estimates are updated later.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. top_labor_action_advisor.py now dynamic.

## Run 1387 — 2026-12-04T02:20:00Z
- Objective: Provide actionable soft flags and suggestions for the highest recurring labor stages (Script draft + final) so agents can reduce review minutes without credentials.
- Action: Added tools/top_labor_action_advisor.py which lists top stages from the labor map and, for a given packet, parses script.md (via phrase_utils) to flag total words out of band, short/long sections, hook length issues, and light repetition. Prints suggested existing assistant commands. Soft informational only. Does not invent content or call YouTube. Verified by local execution on sample packet.
- Result: Future agents have a one-command way to get packet-specific high-impact script review hints that target the largest recurring minutes. Estimated small reduction in script review / decision time. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: content pushed; local python3 tools/top_labor_action_advisor.py and with sample packet succeeded and printed expected flags.
- Discovery: Packet-aware advisor reduces rediscovery of which script issues to address first during long stalls.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. top_labor_action_advisor.py now available.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
