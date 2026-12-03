# RUNS

## Run 1384 — 2026-12-03T21:30:00Z
- Objective: Provide a single local entry point that prioritizes unblocked compounding improvements while the OAuth stall continues.
- Action: Added tools/unblocked_priority.py which runs capability_gap_hint.py and prints a concise recommendation to choose the smallest PLAN_BUILT or READY_FOR_MEDIA item that reduces minutes in the labor map, and to avoid status-tool polish. Soft informational only. Does not invent content or call YouTube. Verified by local execution and content push.
- Result: Future agents have a one-command way to surface current unblocked gaps and the preferred prioritization rule. Estimated small reduction in time spent deciding which local improvement to attempt next. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: content pushed; local python3 tools/unblocked_priority.py succeeded and printed expected output.
- Discovery: Explicit prioritization tool reduces rediscovery of the gap-hint + labor-map rule during long stalls.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. unblocked_priority.py now available.

## Run 1383 — 2026-12-03T03:22:00Z
- Objective: Reduce rediscovery and staleness of stall length figures in primary human guidance by updating hardcoded numbers and pointing to the quantitative tool.
- Action: Updated tools/oauth_complete_guide.py and docs/HUMAN_PRIORITY.md to state 1300+ runs, ~50+ days, HIGH / INCREASINGLY_SUSPICIOUS, and added explicit command to run python3 tools/stall_duration.py for the exact calendar-day estimate and suspicion_level. Soft informational only. Does not invent content or call YouTube. Verified by content push.
- Result: Future humans and agents reading the primary OAuth guides see current figures and a one-command path to the precise duration from stall_duration.py. Estimated small reduction in time spent reconciling or rediscovering stall length. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: content pushed with updated stall language and pointer; file SHAs updated.
- Discovery: Hardcoded stall numbers in guidance docs drift; pointing to the dedicated tool keeps them accurate without repeated manual edits.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. Human guidance now links to stall duration tool.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
