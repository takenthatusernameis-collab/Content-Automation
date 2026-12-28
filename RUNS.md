# RUNS

## Run 1501 — 2026-12-28T11:30:00Z
- Objective: Reduce decision labor on the research stage (that feeds the highest-labor script stage) by delivering a single prioritized action list that aggregates idea presence, research/sources presence, claim count, and unfilled sources.
- Action: Added tools/research_priority_actions.py and contract. Soft ranked top 3–5 actions with exact next tool commands. Soft only; no invented sources or claims, no writes.
- Result: New reusable one-command path that collapses multiple research checks into one ranked package, compounding across every future packet. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~55 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files created via GitHub API (commit 34d5347). Contract mirrors proven priority pattern (fail-closed on missing path + help succeeds). Local contract passed.
- Discovery: Research is a recurring 4–8 min stage that directly improves script quality; a priority aggregator parallel to the top three stages further reduces sequential decision surface without inventing citations.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md). Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness. Always verify code after claimed enhancements.

## Run 1500 — 2026-12-27T20:15:00Z
- Objective: Reduce decision labor on the assembly stage by delivering a single prioritized action list that aggregates selected-take presence/size, cards signal, timeline/plan presence, and export/master status.
- Action: Added tools/assembly_priority_actions.py and contract. Soft ranked top 3–5 actions with exact next tool commands. Soft only; no invented media, no writes, no ffmpeg execute.
- Result: New reusable one-command path that collapses multiple assembly checks into one ranked package, compounding across every future packet. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files created via GitHub API (commits a48babd and 1128c79). Contract mirrors proven script/narration priority pattern (fail-closed on missing path + help succeeds).
- Discovery: Assembly is the third-highest recurring stage (0–15 min). A priority aggregator parallel to the recent script and narration tools further reduces sequential decision surface without inventing media or changing hard gates in assemble.py / media_qa.py.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md). Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness. Always verify code after claimed enhancements.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
