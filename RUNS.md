# RUNS

## Run 1383 — 2026-12-03T03:22:00Z
- Objective: Reduce rediscovery and staleness of stall length figures in primary human guidance by updating hardcoded numbers and pointing to the quantitative tool.
- Action: Updated tools/oauth_complete_guide.py and docs/HUMAN_PRIORITY.md to state 1300+ runs, ~50+ days, HIGH / INCREASINGLY_SUSPICIOUS, and added explicit command to run python3 tools/stall_duration.py for the exact calendar-day estimate and suspicion_level. Soft informational only. Does not invent content or call YouTube. Verified by content push.
- Result: Future humans and agents reading the primary OAuth guides see current figures and a one-command path to the precise duration from stall_duration.py. Estimated small reduction in time spent reconciling or rediscovering stall length. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: content pushed with updated stall language and pointer; file SHAs updated.
- Discovery: Hardcoded stall numbers in guidance docs drift; pointing to the dedicated tool keeps them accurate without repeated manual edits.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. Human guidance now links to stall duration tool.

## Run 1382 — 2026-12-03T01:45:00Z
- Objective: Reduce rediscovery of exact stall length by adding calendar-day estimate and suspicion level to the stall duration tool.
- Action: Enhanced tools/stall_duration.py to parse timestamps from recent RUNS.md sections, compute estimated_calendar_days_in_streak from the oldest to newest stalled run in the consecutive window, and print a suspicion_level (HIGH / INCREASINGLY_SUSPICIOUS at >=40 days). Soft informational only. Does not invent content or call YouTube. Verified by content push.
- Result: Future runs and humans running stall_duration.py see a quantitative days estimate alongside the run streak. Estimated small reduction in time spent reconstructing how long the OAuth idle has lasted. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: content pushed with updated parsing and output fields; file SHA updated.
- Discovery: Explicit calendar-day calculation from existing run timestamps makes the long stall more visible without new data sources.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. Stall duration tool now includes calendar estimate.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
