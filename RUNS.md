# RUNS

## Run 1506 — 2026-12-29T12:19:00Z
- Objective: Reduce decision labor on the Cards / visuals stage (that feeds assembly) by delivering a single prioritized action list that aggregates assets.md planned cards, PNG presence/size, and status.
- Action: Added tools/cards_priority_actions.py and contract. Soft ranked top 3–5 actions with exact next tool commands. Soft only; no invented cards, no writes, no generation.
- Result: New reusable one-command path that collapses multiple Cards checks into one ranked package, compounding across every future packet. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~55 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files created via GitHub API (commit 20753adbe45528c6abc7b395ce5b0313b4d849f2). Contents verified by re-fetch. Contract mirrors proven priority pattern (fail-closed on missing path + help succeeds).
- Discovery: Cards is a recurring 0–5 min stage; a priority aggregator parallel to the top stages further reduces sequential decision surface without inventing media.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md). Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness. Always verify code after claimed enhancements.

## Run 1505 — 2026-12-28T20:30:00Z
- Objective: Reduce decision labor on the QA stage (that feeds assembly and publish) by delivering a single prioritized action list that aggregates QA artifact status, selected-take presence, card PNG count, and export ftyp.
- Action: Added tools/qa_priority_actions.py and contract. Soft ranked top 3–5 actions with exact next tool commands. Soft only; no invented media or PASS, no writes.
- Result: New reusable one-command path that collapses multiple QA checks into one ranked package, compounding across every future packet. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~55 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files created via GitHub API (commits e8afdf141d1673cc98862531298f34b001aa0a9d and 8665b792d8043ff9bc8a61abdabf564ee25abd4f). Contents verified by re-fetch. Contract mirrors proven priority pattern (fail-closed on missing path + help succeeds).
- Discovery: QA is a recurring 2–5 min stage; a priority aggregator parallel to the top stages further reduces sequential decision surface without inventing media.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md). Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness. Always verify code after claimed enhancements.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
