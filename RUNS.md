# RUNS

## Run 1389 — 2026-12-04T22:22:00Z
- Objective: Improve reliability of shared labor estimates so prioritization tools stay consistent with the current labor map without hardcoded values that can drift.
- Action: Updated tools/labor_estimates.py to dynamically parse docs/labor_reduction_map.md on import, refresh low/high for each stage (exclude OAuth, handle complex ranges by outer numbers), and keep existing presence-bonus logic and tool mappings. Soft estimates only. Does not invent content or call YouTube.
- Result: All consumers of labor_estimates (prioritized_spotcheck.py, review_dashboard.py, human_review_priority.py) now use map-synced midpoints. Estimated small reduction in future maintenance and risk of stale prioritization. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: content pushed (commit 094d99eb); logic reviewed against map structure; falls back to prior hardcoded if map missing.
- Discovery: Shared module + dynamic parse prevents drift across multiple review tools when labor map estimates are later adjusted.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. labor_estimates now dynamic.

## Run 1388 — 2026-12-04T04:15:00Z
- Objective: Improve reliability of labor-targeting advice so agents can always see the current highest recurring stages without hard-coded lists that can drift.
- Action: Enhanced tools/top_labor_action_advisor.py to dynamically parse docs/labor_reduction_map.md (exclude one-time OAuth row), compute midpoints, and print the top 3 stages with matching tool suggestions. Also prefers draft.md over script.md for packet analysis and soft flags. Soft informational only. Does not invent content or call YouTube. Verified by local execution.
- Result: Future agents have a more accurate one-command advisor that stays in sync with the labor map. Estimated small reduction in rediscovery / decision time when choosing which stage to improve next. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: content pushed; local python3 tools/top_labor_action_advisor.py succeeded and printed dynamic top stages (Narration future, Script draft, Script final) matching the map.
- Discovery: Dynamic parsing prevents the advisor from going stale if the labor map estimates are updated later.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. top_labor_action_advisor.py now dynamic.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
