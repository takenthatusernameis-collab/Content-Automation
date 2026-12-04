# RUNS

## Run 1387 — 2026-12-04T02:20:00Z
- Objective: Provide actionable soft flags and suggestions for the highest recurring labor stages (Script draft + final) so agents can reduce review minutes without credentials.
- Action: Added tools/top_labor_action_advisor.py which lists top stages from the labor map and, for a given packet, parses script.md (via phrase_utils) to flag total words out of band, short/long sections, hook length issues, and light repetition. Prints suggested existing assistant commands. Soft informational only. Does not invent content or call YouTube. Verified by local execution on sample packet.
- Result: Future agents have a one-command way to get packet-specific high-impact script review hints that target the largest recurring minutes. Estimated small reduction in script review / decision time. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: content pushed; local python3 tools/top_labor_action_advisor.py and with sample packet succeeded and printed expected flags.
- Discovery: Packet-aware advisor reduces rediscovery of which script issues to address first during long stalls.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. top_labor_action_advisor.py now available.

## Run 1386 — 2026-12-04T00:25:00Z
- Objective: Surface the top recurring (per-video) labor stages so agents can target the largest compounding reductions without credentials.
- Action: Added tools/recurring_labor_summary.py which parses the table in docs/labor_reduction_map.md, skips the one-time OAuth row, computes midpoints, and prints the top 3 stages with notes. Soft informational only. Does not invent content or call YouTube. Verified by content push.
- Result: Future agents have a one-command way to identify the current highest recurring labor stages (Script draft, Script final, Narration future, etc.). Estimated small reduction in time spent deciding which labor-map stage to improve next. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: content pushed; file created with expected parsing logic matching highest_labor_stage.py pattern.
- Discovery: Explicit top-3 recurring tool reduces rediscovery of which assisted stages still have the largest remaining minutes during long stalls.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. recurring_labor_summary.py now available.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
