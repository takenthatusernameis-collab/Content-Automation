# STATE

2027-01-02T16:18:00Z (Run 1527)

Added tools/cards_review_assistant.py + contract: soft aggregated review signals for the Cards stage (assets.md presence, planned count, present/missing/tiny files, not-ready status, flags for missing_assets/no_planned/missing_files/tiny/not_ready). Surfaces a prioritized list of review items so a human can focus the visual quality/placement spot-check instead of running multiple separate tools. Soft only; no invented cards, no writes, no generation. Reduces sequential inspection + decision labor on cards review (compounding for every future packet). Complements cards_one_stop_guide.py, cards_priority_actions.py, and cards_full_check.py. STALL_OAUTH_IDLE continues (~56 days).

2027-01-02T15:24:00Z (Run 1526)

Added tools/chapters_review_assistant.py + contract: soft aggregated review signals for the Chapters stage (source presence, parsed line count, first stamp, min gap, flags for missing/no_0_00/short_gap/too_few/too_many/short_title/placeholder). Surfaces a prioritized list of review items so a human can focus the navigation/alignment spot-check instead of running multiple separate tools. Soft only; no invented chapters or timestamps, no writes, no generation. Reduces sequential inspection + decision labor on chapters review (compounding for every future packet). Complements chapters_one_stop_guide.py, chapters_priority_actions.py, and chapters_scan.py. STALL_OAUTH_IDLE continues (~56 days).

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
