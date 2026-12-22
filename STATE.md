# STATE

2026-12-22T17:00:00Z (Run 1474)

After Run 1473. Added tools/caption_full_check.py: a soft combined checker that parses captions.srt, extracts timing/duration/CPS/line lengths, flags fast/slow CPS, long/short cues, near-max lines, large gaps, summarizes, and prints recommended next tools. Added tools/caption_full_check_contract.py. Reduces captions spot-check labor (3–6 min) that feeds the publish path by delivering one consolidated extraction + flags + summary report with next actions. Soft only; no invented content. Complements caption_labor_action_plan.py and caption_spotcheck_assistant.py. Verified by local contract (fail-closed + help). STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-22T15:30:00Z (Run 1473)

After Run 1472. Added tools/metadata_full_check.py: a soft combined checker that extracts title/description/tags from metadata files (bundle/titles/description/tags), checks presence/length/placeholders/tag count, soft-matches against channel patterns (stall/system/default language), flags issues, and prints recommended next tools. Added tools/metadata_full_check_contract.py. Reduces metadata-stage inspection labor (1–3 min) that feeds the publish path by delivering one consolidated extraction + completeness + alignment report with next actions. Soft only; no invented content. Complements metadata_labor_action_plan.py and metadata_spotcheck_assistant.py. Verified by local contract (fail-closed + help) and sample packet run. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
