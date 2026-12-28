# PROGRESS

- Added tools/post_publish_priority_actions.py and contract. Soft ranked action list aggregating provider_video_id presence, privacy, feedback collection status, and experiment_baseline presence into top 3–5 next commands. Reduces sequential check + decision labor on the post-publish stage (~part of 3–8 min once an id exists) that feeds the experiment loop for every future packet. Soft only; no invented IDs or metrics. Advances post-publish readiness.

- Added tools/research_priority_actions.py and contract. Soft ranked action list aggregating idea presence, research/sources presence, claim count, and unfilled sources into top 3–5 next commands. Reduces sequential check + decision labor on the research stage (~part of 4–8 min) that feeds script for every future packet. Soft only; no invented sources. Advances research readiness.

- Added tools/assembly_priority_actions.py and contract. Soft ranked action list aggregating selected-take presence/size, cards signal, timeline/plan presence, and export/master status into top 3–5 next commands. Reduces sequential check + decision labor on the assembly stage (~part of 0–15 min) that feeds export for every future packet. Soft only; no invented media. Advances assembly readiness.

Updated: 2026-12-28T12:30:00Z (Run 1502)

## Latest measurable delta
- Added tools/post_publish_priority_actions.py and post_publish_priority_actions_contract.py. Soft ranked top actions from existing soft signals (video id, privacy, feedback, baseline). No invented IDs/metrics, no writes. Reduces sequential decision labor on the post-publish stage (3–8 min) for every future packet.
- Videos published: 0. STALL_OAUTH_IDLE continues (~55 days). No provider write. Pre-upload path unchanged.

Older progress notes live in `docs/progress_archive.md`. Do not paste the archive back.
