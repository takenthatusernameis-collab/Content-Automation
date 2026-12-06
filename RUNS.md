# RUNS

## Run 1395 — 2026-12-06T02:20:00Z
- Objective: Improve reliability and consistency of spoken-word band targets across expansion tools by introducing a single source of truth.
- Action: Created tools/word_bands.py with canonical TARGETS and classify/midpoint helpers matching docs/format.md. Updated tools/draft_expansion_planner.py to import from it. Other coaches (draft_expansion_coach, draft_word_progress, draft_short_beat_coach) and script_focus_spotcheck can adopt the import next. Soft only; no invented content.
- Result: Future expansions and reviews use identical bands (hook 20-35, payoff 40-70, beat 140-220, cta 40-80, total 900-1500), reducing inconsistency and human confusion. Estimated small reduction in decision overhead for script stages across many videos. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: local py_compile succeeded; sample run of updated planner on videos/sample-001-why-systems-beat-motivation produced expected table with new shared bands; content reviewed, no invent paths.
- Discovery: Shared band definitions compound the value of all expansion planners and coaches by eliminating drift between tools.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. word_bands.py now available; update remaining tools to import it.

## Run 1394 — 2026-12-06T01:15:00Z
- Objective: Reduce recurring human expansion decision + free-form padding time on the two highest labor stages by adding a precise word-band delta planner.
- Action: Created tools/draft_expansion_planner.py (parses draft.md or script.md, classifies sections, counts spoken words, prints current / midpoint / signed delta / status table plus priority expansion targets and recommended next). Soft informational only. Does not invent content or call YouTube.
- Result: Future agents and humans receive exact numeric targets (e.g. "add ~157 words to Beat 1") instead of only SHORT/LONG flags, reducing free-form expansion effort and decision overhead for script draft/expand stages. Estimated small reduction in script review + expansion time across many videos. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: local py_compile succeeded; sample runs on videos/sample-001-why-systems-beat-motivation and videos/002-... produced expected tables and deltas; content reviewed for correct band logic matching format.md, no invent paths.
- Discovery: Precise midpoint deltas compound the existing coaches and focus spotcheck by turning qualitative flags into quantitative expansion plans.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. draft_expansion_planner.py now available.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
