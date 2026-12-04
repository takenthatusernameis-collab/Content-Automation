# RUNS

## Run 1390 — 2026-12-05T01:35:00Z
- Objective: Reduce recurring human review minutes on the highest labor stages (script draft + expand) by adding a reusable soft structure checker for required format segments.
- Action: Created tools/format_structure_spotcheck.py (parses draft.md or script.md, classifies Hook/Payoff/CTA/beats, flags missing required segments or beats outside 4–7 per docs/format.md). Updated tools/spotcheck_suite.py to include it as the 17th stage and extended raised_flags keywords. Soft informational only. Does not invent content or call YouTube.
- Result: Future agents and humans can run one suite command that now also surfaces structure gaps early. Estimated small reduction in script review scan time across many videos. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: content pushed (commits 557a93e5, 7da3587a); file contents reviewed for correct classification logic and no invent paths; suite list updated.
- Discovery: Explicit format-segment presence check was not previously aggregated; complements word-band assistants.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. format_structure_spotcheck.py + suite update available.

## Run 1389 — 2026-12-04T22:22:00Z
- Objective: Improve reliability of shared labor estimates so prioritization tools stay consistent with the current labor map without hardcoded values that can drift.
- Action: Updated tools/labor_estimates.py to dynamically parse docs/labor_reduction_map.md on import, refresh low/high for each stage (exclude OAuth, handle complex ranges by outer numbers), and keep existing presence-bonus logic and tool mappings. Soft estimates only. Does not invent content or call YouTube.
- Result: All consumers of labor_estimates (prioritized_spotcheck.py, review_dashboard.py, human_review_priority.py) now use map-synced midpoints. Estimated small reduction in future maintenance and risk of stale prioritization. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: content pushed (commit 094d99eb); logic reviewed against map structure; falls back to prior hardcoded if map missing.
- Discovery: Shared module + dynamic parse prevents drift across multiple review tools when labor map estimates are later adjusted.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. labor_estimates now dynamic.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
