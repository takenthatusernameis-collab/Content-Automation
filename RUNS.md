# RUNS

## Run 1504 — 2026-12-28T17:30:00Z
- Objective: Reduce decision labor on the captions stage (that feeds the publish path) by delivering a single prioritized action list that aggregates file presence, cue count, CPS, duration, line length, and gap flags.
- Action: Added tools/caption_priority_actions.py and contract. Soft ranked top 3–5 actions with exact next tool commands. Soft only; no invented cues or timings, no writes.
- Result: New reusable one-command path that collapses multiple caption checks into one ranked package, compounding across every future packet. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~55 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files created via GitHub API (commits d546d009 and 82d8bb42). Contents verified by re-fetch. Contract mirrors proven priority pattern (fail-closed on missing path + help succeeds).
- Discovery: Captions is a recurring 3–6 min stage; a priority aggregator parallel to the top stages further reduces sequential decision surface without inventing content.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md). Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness. Always verify code after claimed enhancements.

## Run 1503 — 2026-12-28T16:40:00Z
- Objective: Reduce decision labor on the experiment decide stage (that feeds the improvement and optimization loop) by delivering a single prioritized action list that aggregates baseline/decision presence, placeholder flags, allowed change, numeric baseline, reason quality, and source quality.
- Action: Added tools/experiment_priority_actions.py and contract. Soft ranked top 3–5 actions with exact next tool commands. Soft only; no invented baselines, decisions, or metrics, no writes.
- Result: New reusable one-command path that collapses multiple experiment checks into one ranked package, compounding across every future packet. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~55 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files created via GitHub API (commits a735af2 and 29538fa). Contract mirrors proven priority pattern (fail-closed on missing path + help succeeds).
- Discovery: Experiment decide is a recurring 3–7 min stage once real metrics exist; a priority aggregator parallel to the top stages further reduces sequential decision surface and advances readiness without inventing analytics.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md). Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness. Always verify code after claimed enhancements.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
