# STATE

2026-12-23T14:40:00Z (Run 1478)

After Run 1477. Added tools/narration_full_check.py: a soft combined checker that extracts script presence and approximate spoken word count, finds selected take under packet vo/, reports size, reads vo_session.md status, flags missing_script/low_spoken_words/selected_take_missing/vo_session_missing/placeholder/tiny, summarizes, and prints recommended next tools. Added tools/narration_full_check_contract.py. Reduces narration / Selected VO inspection labor (0–30 min) that feeds the assembly path by delivering one consolidated extraction + flags + summary report with next actions. Soft only; no invented content, no TTS, no generation. Complements narration_labor_action_plan.py and vo_session.py. Verified by local contract (fail-closed + help). STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-23T10:15:00Z (Run 1477)

After Run 1476. Added tools/cards_full_check.py: a soft combined checker that parses assets.md for planned cards, extracts presence/size/status counts (planned, present, missing, not_ready, tiny), flags missing_assets/no_planned_cards/missing_files/not_ready/tiny, summarizes, and prints recommended next tools. Added tools/cards_full_check_contract.py. Reduces cards / visuals inspection labor (0–5 min) that feeds the assembly path by delivering one consolidated extraction + flags + summary report with next actions. Soft only; no invented content, no generation, no commits of PNGs. Complements cards_labor_action_plan.py and assets_spotcheck_assistant.py. Verified by local contract (fail-closed + help). STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-23T07:25:00Z (Run 1476)

After Run 1475. Added tools/assembly_full_check.py: a soft combined checker that finds selected VO under packet vo/, extracts cards planned/present counts, inspects export/master.mp4 size and ftyp header, checks ffmpeg on PATH, flags missing_vo/missing_cards/cards_incomplete/no_ffmpeg/missing_export/export_too_small/invalid_header, summarizes, and prints recommended next tools. Added tools/assembly_full_check_contract.py. Reduces Master assembly / export inspection labor (0–15 min) that feeds the publish path by delivering one consolidated extraction + flags + summary report with next actions. Soft only; no invented content, no execute. Complements assembly_labor_action_plan.py and assembly_spotcheck_assistant.py. Verified by local contract (fail-closed + help). STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
