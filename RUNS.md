## Run 1361 — 2026-11-28T22:20:00Z
- Objective: Reduce recurring human minutes on research verification by providing a structured presence/count/flag list instead of raw research.md scanning.
- Action: Created tools/research_spotcheck_assistant.py that parses research.md (status, Sources, Facts allowed, Spoken-number scan) and prints soft flags for stub/fixture, placeholder sources, no real sources/facts, spoken numbers without sources. Updated tools/spotcheck_suite.py to invoke it as the eighth assistant. Does not invent content or write packet files. Hard gates remain claim_scan.py and research_verification_checklist.py. Verified by re-fetch after push.
- Result: Future packets can run the assistant (or suite) for faster human review of research.md. Estimated reduction in research/idea lock stage by ~1-2 minutes. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: post-push get_file_contents confirms full tool content in tools/research_spotcheck_assistant.py and updated suite.
- Discovery: Structured soft-flag list for research.md sections directly targets the remaining manual research review labor without adding another hard gate or inventing sources.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection. Always verify code after claimed enhancements. Research spot-check assistant available.

## Run 1360 — 2026-11-28T19:20:00Z
- Objective: Reduce recurring human minutes on experiment decide review by providing a structured presence/length/flag list instead of raw experiment_baseline.json + experiment_decision.json scanning.
- Action: Created tools/experiment_spotcheck_assistant.py that loads the JSON files (if present) and prints hypothesis/change/metric/baseline/source (or decision/reason/source) with soft flags for missing/placeholder/invalid allowed change or decision type/non-numeric baseline/short or rejected source. Updated tools/spotcheck_suite.py to invoke it as the seventh assistant. Does not invent content or write packet files. Hard gates remain experiment_loop.py. Verified by local py_compile before push and re-fetch after.
- Result: Future packets can run the assistant (or suite) for faster human review of experiment files. Estimated reduction in experiment decide stage from 5–10 to ~3–7 minutes. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: post-push get_file_contents confirms full tool content; py_compile passed locally.
- Discovery: Structured soft-flag list for experiment JSON fields directly targets the remaining manual experiment review labor without adding another hard gate or inventing metrics.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection. Always verify code after claimed enhancements. Experiment spot-check assistant available.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
