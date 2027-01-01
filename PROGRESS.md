# PROGRESS

- Added tools/research_review_assistant.py and contract. Soft aggregated review signals for the high-labor research stage (idea presence, research/sources presence, claim count, unfilled source rows, soft unused claims vs draft/script, basic idea alignment). Surfaces a prioritized list of review items so a human can focus source fill and grounding check instead of running multiple separate tools. Soft only; no invented sources or claims. Reduces sequential inspection + decision labor on research review (compounding for every future packet).

- Added tools/narration_review_assistant.py and contract. Soft aggregated review signals for the high-labor narration stage (script readiness, selected take presence/size/duration, vo_session status, prioritized listen points). Surfaces a focused list of review items so a human can target the ear spot-check instead of running multiple separate tools. Soft only; no invented audio or media. Reduces sequential inspection + decision labor on narration spot-check (compounding for every future packet).

- Added tools/script_review_assistant.py and contract. Soft aggregated review signals for the high-labor script stage (word band, hook/structure, soft claims, anti-slop, simple cadence). Surfaces a prioritized list of review items so a human can focus the read-aloud and edit pass instead of running four separate tools. Soft only; no invented content or media. Reduces sequential inspection + decision labor on script review (compounding for every future packet).

- Added tools/high_labor_minutes_next.py and contract. Soft remaining-minutes estimate + single highest-leverage next tool for the four highest recurring labor stages (script, research, narration, assembly). Inspects basic presence signals, ranks incomplete by labor-map midpoints, sums approximate remaining minutes, and surfaces only the top next command. Reduces sequential inspection + prioritization labor on the most expensive stages (compounding for every future packet). Soft only; no invented content or media.

Updated: 2027-01-01T14:36:00Z (Run 1521)

## Latest measurable delta
- Added tools/research_review_assistant.py and research_review_assistant_contract.py. Soft focused review signals for research stage. No invented sources, no writes. Reduces multi-tool sequential review labor on the research stage that feeds script for every future packet.
- Videos published: 0. STALL_OAUTH_IDLE continues (~56 days). No provider write. Pre-upload path unchanged.

Older progress notes live in `docs/progress_archive.md`. Do not paste the archive back.
