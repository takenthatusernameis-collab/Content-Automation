## Run 1374 — 2026-12-01T19:35:00Z
- Objective: Improve accuracy of labor-map remaining-minutes estimates so review prioritization tools focus human time more effectively.
- Action: Enhanced tools/labor_estimates.py with additional presence bonuses: narration (vo_session.md or vo_origin.md → 0.6), cards (assets.md → 0.4), timeline (render.md → 0.3), studio (chapters.md → 0.2), experiment (feedback.md → 0.2). Existing bonuses unchanged. Soft estimates only. Does not invent content or write packet files. Verified by re-fetch after push (full content correct).
- Result: Remaining-minutes estimates for prepared packets are now lower and more realistic for those stages. Prioritized_spotcheck, review_dashboard, and human_review_priority will surface better-focused suggestions. Estimated small reduction in wasted review minutes across future packets. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: post-push get_file_contents confirms new presence-bonus conditions present in estimate_remaining.
- Discovery: Simple additional file-presence signals for more stages improve estimate fidelity without full scans or hard gates.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection. Always verify code after claimed enhancements. Shared labor estimates now more precise.

## Run 1373 — 2026-12-01T01:26:00Z
- Objective: Eliminate duplication and future drift risk in labor-map remaining-minutes estimates used by review prioritization tools.
- Action: Created tools/labor_estimates.py containing the single STAGE_ESTIMATES dict and estimate_remaining function (midpoints + presence bonuses + suggested tools). Refactored tools/prioritized_spotcheck.py, tools/review_dashboard.py, and tools/human_review_priority.py to import from the shared module instead of maintaining private copies. Does not invent content or write packet files. Hard gates remain elsewhere. Verified by re-fetch after push (import statements present, full content correct).
- Result: Future labor-map or presence-bonus updates require a change in only one place. Estimated reduction in maintenance minutes and inconsistency risk across future runs. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: post-push get_file_contents confirms labor_estimates.py exists and the three tools import estimate_remaining from it.
- Discovery: Repeated copy-paste of estimation logic across three recent tools created an avoidable consistency hazard; extracting it is a small reusable infrastructure improvement that compounds.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection. Always verify code after claimed enhancements. Shared labor estimates available.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
