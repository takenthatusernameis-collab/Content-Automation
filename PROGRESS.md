# PROGRESS

- Added tools/narration_review_assistant.py and contract. Soft aggregated review signals for the high-labor narration stage (script readiness, selected take presence/size/duration, vo_session status, prioritized listen points). Surfaces a focused list of review items so a human can target the ear spot-check instead of running multiple separate tools. Soft only; no invented audio or media. Reduces sequential inspection + decision labor on narration spot-check (compounding for every future packet).

- Added tools/script_review_assistant.py and contract. Soft aggregated review signals for the high-labor script stage (word band, hook/structure, soft claims, anti-slop, simple cadence). Surfaces a prioritized list of review items so a human can focus the read-aloud and edit pass instead of running four separate tools. Soft only; no invented content or media. Reduces sequential inspection + decision labor on script review (compounding for every future packet).

- Added tools/high_labor_minutes_next.py and contract. Soft remaining-minutes estimate + single highest-leverage next tool for the four highest recurring labor stages (script, research, narration, assembly). Inspects basic presence signals, ranks incomplete by labor-map midpoints, sums approximate remaining minutes, and surfaces only the top next command. Reduces sequential inspection + prioritization labor on the most expensive stages (compounding for every future packet). Soft only; no invented content or media.

- Added tools/high_labor_full_check.py and contract. Soft combined status summary for the four highest recurring labor stages (script, research, narration, assembly). Inspects presence and simple signals, ranks by labor-map midpoints, and surfaces the single highest-leverage next tool. Reduces multi-tool sequential inspection labor on the most expensive stages (compounding for every future packet). Soft only; no invented content or media.

Updated: 2026-12-31T22:20:00Z (Run 1520)

## Latest measurable delta
- Added tools/narration_review_assistant.py and narration_review_assistant_contract.py. Soft focused review signals for narration stage. No invented audio, no writes. Reduces multi-tool sequential spot-check labor on the highest-variance stage for every future packet.
- Videos published: 0. STALL_OAUTH_IDLE continues (~55 days). No provider write. Pre-upload path unchanged.

Older progress notes live in `docs/progress_archive.md`. Do not paste the archive back.
