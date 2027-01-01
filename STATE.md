# STATE

2027-01-01T14:36:00Z (Run 1521)

Added tools/research_review_assistant.py + contract: soft aggregated review signals for the high-labor research stage (idea presence, research/sources presence, claim count, unfilled source rows, soft unused claims vs draft/script, basic idea alignment). Surfaces a prioritized list of review items so a human can focus source fill and grounding check instead of running multiple separate tools. Soft only; no invented sources or claims, no writes, no generation. Reduces sequential inspection + decision labor on research review (compounding for every future packet). Complements research_full_check.py, research_gap_filler.py, and claim_source_table.py. STALL_OAUTH_IDLE continues (~56 days).

2026-12-31T22:20:00Z (Run 1520)

Added tools/narration_review_assistant.py + contract: soft aggregated review signals for the high-labor narration stage (script readiness, selected take presence/size/duration, vo_session status, prioritized listen points for start/middle/end). Surfaces a focused list of review items so a human can target the ear spot-check instead of running multiple separate tools. Soft only; no invented audio or media, no writes, no generation. Reduces sequential inspection + decision labor on narration spot-check (compounding for every future packet). Complements narration_full_check.py, media_qa.py, and vo_session.py. STALL_OAUTH_IDLE continues (~55 days).

2026-12-31T20:16:00Z (Run 1519)

Added tools/script_review_assistant.py + contract: soft aggregated review signals for the high-labor script stage (word band, hook/structure, soft claims, anti-slop, simple cadence). Surfaces a prioritized list of review items so a human can focus the read-aloud and edit pass instead of running four separate tools. Soft only; no invented content or media, no writes, no generation. Reduces sequential inspection + decision labor on script review (compounding for every future packet). Complements words.py, claim_scan.py, quality_scan.py, and cadence_repetition_scan.py. STALL_OAUTH_IDLE continues (~55 days).

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
