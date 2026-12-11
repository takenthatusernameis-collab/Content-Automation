# RUNS

## Run 1420 — 2026-12-11T06:20:00Z
- Objective: Improve reliability of the captions spot-check assistant so future runs and humans can verify the structured cue list + soft flags surface for the Captions spot-check stage fail-closed without manual inspection.
- Action: Created tools/caption_spotcheck_assistant_contract.py. It runs the tool against the Q1 sample packet (which has captions.srt) and asserts exit 0, header presence, cue count, soft flag summary, flag types (near_max/long), hard-gate pointer, and no-invent/no-write declaration. Integrated into contracts_suite (auto-discovered; now ~105 contracts). Soft only; no invented content.
- Result: Reliability lock added for caption_spotcheck_assistant.py. Estimated small compounding reduction in future verification labor and regression risk for the structured review list that reduces captions spot-check minutes (3-6 est.). Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Contract created and executed locally; returned PASS. Full contracts_suite auto-discovery will include it. No invented content.
- Discovery: A thin contract that reuses the existing sample packet (with captions.srt) and asserts output structure provides reusable reliability for the captions assistant without new analysis or status-tool polish.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. caption_spotcheck_assistant_contract.py now available.

## Run 1419 — 2026-12-11T05:12:00Z
- Objective: Improve reliability of the consolidated script full review coach so future runs and humans can verify the combined progress+expansion+quality surface for the highest-labor script stages fail-closed without manual inspection.
- Action: Created tools/script_full_review_coach_contract.py. It runs the tool against the Q1 sample packet and asserts exit 0, header presence, progress table (Words/Mid/Delta/Status), expansion section, quality signals section, recommended next, copy-paste command, and soft/no-invent declaration. Integrated into contracts_suite (auto-discovered; now ~104 contracts). Soft only; no invented content.
- Result: Reliability lock added for script_full_review_coach.py. Estimated small compounding reduction in future verification labor and regression risk for the consolidated expansion+quality tool targeting Script draft + originality and Script final / expand. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Contract created and executed locally; returned PASS. Full contracts_suite auto-discovery will include it. No invented content.
- Discovery: A thin contract that reuses the existing sample packet and asserts output structure provides reusable reliability for the full review coach without new analysis or status-tool polish.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Always verify code after claimed enhancements. script_full_review_coach_contract.py now available.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
