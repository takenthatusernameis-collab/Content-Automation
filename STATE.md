# STATE

2027-01-01T15:32:00Z (Run 1522)

Added tools/assembly_review_assistant.py + contract: soft aggregated review signals for the high-labor assembly stage (selected take presence/size, cards planned vs present, timeline/plan presence, export/master presence/size/ftyp header). Surfaces a prioritized list of review items so a human can focus the master spot-check instead of running multiple separate tools. Soft only; no invented media, no writes, no ffmpeg execute. Reduces sequential inspection + decision labor on assembly review (compounding for every future packet). Complements assembly_full_check.py, assembly_priority_actions.py, and assembly_spotcheck_assistant.py. STALL_OAUTH_IDLE continues (~56 days).

2027-01-01T14:36:00Z (Run 1521)

Added tools/research_review_assistant.py + contract: soft aggregated review signals for the high-labor research stage (idea presence, research/sources presence, claim count, unfilled source rows, soft unused claims vs draft/script, basic idea alignment). Surfaces a prioritized list of review items so a human can focus source fill and grounding check instead of running multiple separate tools. Soft only; no invented sources or claims, no writes, no generation. Reduces sequential inspection + decision labor on research review (compounding for every future packet). Complements research_full_check.py, research_gap_filler.py, and claim_source_table.py. STALL_OAUTH_IDLE continues (~56 days).

2026-12-31T22:20:00Z (Run 1520)

Added tools/narration_review_assistant.py + contract: soft aggregated review signals for the high-labor narration stage (script readiness, selected take presence/size/duration, vo_session status, prioritized listen points for start/middle/end). Surfaces a focused list of review items so a human can target the ear spot-check instead of running multiple separate tools. Soft only; no invented audio or media, no writes, no generation. Reduces sequential inspection + decision labor on narration spot-check (compounding for every future packet). Complements narration_full_check.py, media_qa.py, and vo_session.py. STALL_OAUTH_IDLE continues (~55 days).

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
