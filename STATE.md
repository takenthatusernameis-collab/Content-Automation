# STATE

2026-12-23T07:25:00Z (Run 1476)

After Run 1475. Added tools/assembly_full_check.py: a soft combined checker that finds selected VO under packet vo/, extracts cards planned/present counts, inspects export/master.mp4 size and ftyp header, checks ffmpeg on PATH, flags missing_vo/missing_cards/cards_incomplete/no_ffmpeg/missing_export/export_too_small/invalid_header, summarizes, and prints recommended next tools. Added tools/assembly_full_check_contract.py. Reduces Master assembly / export inspection labor (0–15 min) that feeds the publish path by delivering one consolidated extraction + flags + summary report with next actions. Soft only; no invented content, no execute. Complements assembly_labor_action_plan.py and assembly_spotcheck_assistant.py. Verified by local contract (fail-closed + help). STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-22T17:20:00Z (Run 1475)

After Run 1474. Added tools/thumbnail_full_check.py: a soft combined checker that finds common thumbnail files, extracts size/dimensions/aspect/mode, flags missing/too_large/too_small/not_16_9/non_preferred/below_min/unreadable, summarizes, and prints recommended next tools. Added tools/thumbnail_full_check_contract.py. Reduces thumbnail review labor (1–3 min) that feeds the publish path by delivering one consolidated extraction + flags + summary report with next actions. Soft only; no invented content. Complements thumbnail_labor_action_plan.py and thumbnail_spotcheck_assistant.py. Verified by local contract (fail-closed + help). STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-22T17:00:00Z (Run 1474)

After Run 1473. Added tools/caption_full_check.py: a soft combined checker that parses captions.srt, extracts timing/duration/CPS/line lengths, flags fast/slow CPS, long/short cues, near-max lines, large gaps, summarizes, and prints recommended next tools. Added tools/caption_full_check_contract.py. Reduces captions spot-check labor (3–6 min) that feeds the publish path by delivering one consolidated extraction + flags + summary report with next actions. Soft only; no invented content. Complements caption_labor_action_plan.py and caption_spotcheck_assistant.py. Verified by local contract (fail-closed + help). STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
