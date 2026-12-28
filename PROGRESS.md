# PROGRESS

- Added tools/research_priority_actions.py and contract. Soft ranked action list aggregating idea presence, research/sources presence, claim count, and unfilled sources into top 3–5 next commands. Reduces sequential check + decision labor on the research stage (~part of 4–8 min) that feeds script for every future packet. Soft only; no invented sources. Advances research readiness.

- Added tools/assembly_priority_actions.py and contract. Soft ranked action list aggregating selected-take presence/size, cards signal, timeline/plan presence, and export/master status into top 3–5 next commands. Reduces sequential check + decision labor on the assembly stage (~part of 0–15 min) that feeds export for every future packet. Soft only; no invented media. Advances assembly readiness.

- Added tools/narration_priority_actions.py and contract. Soft ranked action list aggregating script readiness, selected-take presence/size, and vo_session status into top 3–5 next commands. Reduces sequential check + decision labor on the narration stage (~part of 0–30 min) that feeds assembly for every future packet. Soft only; no invented audio. Advances narration readiness.

Updated: 2026-12-28T11:30:00Z (Run 1501)

## Latest measurable delta
- Added tools/research_priority_actions.py and research_priority_actions_contract.py. Soft ranked top actions from existing soft signals (idea, claims, unfilled). No invented sources, no writes. Reduces sequential decision labor on the research stage (4–8 min) for every future packet.
- Videos published: 0. STALL_OAUTH_IDLE continues (~55 days). No provider write. Pre-upload path unchanged.

Older progress notes live in `docs/progress_archive.md`. Do not paste the archive back.
