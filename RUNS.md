## Run 1371 — 2026-12-01T00:30:00Z
- Objective: Reduce recurring human decision + invocation overhead on which stages still need review by providing a single dashboard that prioritizes remaining minutes and suggests the exact spotcheck command for each high-remaining stage.
- Action: Created tools/review_dashboard.py that applies labor map midpoints with simple file-presence bonuses and, for stages with remaining minutes > 0.1, prints the suggested spotcheck assistant command. Does not invent content or write packet files. Hard gates remain elsewhere. Verified by re-fetch after push (full content present).
- Result: Future packets can run the dashboard for faster human prioritization and one-click guidance to soft-flag lists. Estimated reduction in review-planning + tool-invocation overhead by ~1-3 minutes per packet. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: post-push get_file_contents confirms full tool content in tools/review_dashboard.py.
- Discovery: Combining priority estimates with concrete suggested commands directly targets the human's "what should I review next and how" labor without adding another hard gate or inventing data.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection. Always verify code after claimed enhancements. Review dashboard available.

## Run 1370 — 2026-11-30T19:25:00Z
- Objective: Reduce recurring human decision overhead on which stages still need review by providing a prioritized remaining-minutes list for a packet instead of scanning the labor map or suite summary manually.
- Action: Created tools/human_review_priority.py that applies labor map midpoints with simple file-presence bonuses (idea/research/script/publish/etc.) and prints stages sorted by estimated remaining human minutes. Does not invent content or write packet files. Hard gates remain elsewhere. Verified by local run on sample packet structure and re-fetch after push.
- Result: Future packets can run the estimator (before or after spotcheck_suite.py) for faster human prioritization of review time. Estimated reduction in review-planning overhead by ~1-3 minutes per packet. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: post-push get_file_contents confirms full tool content in tools/human_review_priority.py. Local test produced prioritized list with reduced estimates when key files present.
- Discovery: Prioritized remaining-minutes list based on labor map + presence directly targets the human's "what should I review next" labor without adding another hard gate or inventing data.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection. Always verify code after claimed enhancements. Human review priority estimator available.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
