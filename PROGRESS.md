# PROGRESS

- Added tools/post_publish_labor_estimate.py and contract. Soft remaining human-minutes estimate that ranks incomplete post-publish / experiment stages by labor-map midpoints and recommends matching priority tools. Advances post-publish readiness (compounding once a real private video id exists). Soft only; no invented metrics, baselines, or IDs.

- Added tools/packet_labor_estimate.py and contract. Soft remaining human-minutes estimate that ranks incomplete stages by labor-map midpoints and recommends matching priority tools. Reduces sequential "how much work left / which stage costs the most" decision labor across packets (compounding for every future packet). Soft only; no invented content or media. Advances pre-upload readiness.

- Added tools/packet_priority_actions.py and contract. Soft ranked cross-stage action list aggregating presence signals across major stages into top 3–5 next stage priority tool commands. Reduces sequential "which stage next?" decision labor on the full pre-upload path (compounding for every future packet). Soft only; no invented content or media. Advances pre-upload readiness.

- Added tools/timeline_priority_actions.py and contract. Soft ranked action list aggregating dry-run status (ready_to_assemble, VO, cards, estimates), plan presence, and soft flags into top 3–5 next commands. Reduces sequential check + decision labor on the Timeline / assembly planning stage (~part of 1–3 min) that improves cut accuracy and export readiness for every future packet. Soft only; no invented cuts or timings. Advances pre-upload readiness.

- Added tools/idea_priority_actions.py and contract. Soft ranked action list aggregating presence, missing/short fields, and soft alignment flags into top 3–5 next commands. Reduces sequential check + decision labor on the Idea stage (~part of 2–5 min) that feeds research and the highest-labor script stage for every future packet. Soft only; no invented content or fields. Advances pre-upload readiness.

- Added tools/chapters_priority_actions.py and contract. Soft ranked action list aggregating presence, stamp quality (0:00, gaps >=10s), count, title length, and soft flags into top 3–5 next commands. Reduces sequential check + decision labor on the Chapters stage (~part of 1–4 min) that improves viewer navigation for every future packet. Soft only; no invented chapters or timestamps. Advances pre-upload readiness.

- Added tools/end_screen_priority_actions.py and contract. Soft ranked action list aggregating prep/script presence, duration estimates, CTA signals, and soft flags into top 3–5 next commands. Reduces sequential check + decision labor on the End-screen stage (~part of 1–3 min) that improves viewer navigation and next-video conversion for every future packet. Soft only; no invented timings or cards. Advances pre-upload readiness.

- Added tools/thumbnail_priority_actions.py and contract. Soft ranked action list aggregating file presence, size, dimensions, aspect, and soft flags into top 3–5 next commands. Reduces sequential check + decision labor on the Thumbnail stage (~part of 1–3 min) that feeds the publish path for every future packet. Soft only; no invented images. Advances pre-upload readiness.

- Added tools/metadata_priority_actions.py and contract. Soft ranked action list aggregating title/desc/tags presence, lengths, placeholders, tag count, and alignment flags into top 3–5 next commands. Reduces sequential check + decision labor on the Metadata stage (~part of 1–3 min) that feeds the publish path for every future packet. Soft only; no invented metadata. Advances pre-upload readiness.

Updated: 2026-12-30T22:20:00Z (Run 1515)

## Latest measurable delta
- Added tools/post_publish_labor_estimate.py and post_publish_labor_estimate_contract.py. Soft ranked incomplete post-publish stages by ~minutes from labor map. No invented metrics or IDs, no writes. Advances post-publish readiness for every future packet once a real video id exists.
- Videos published: 0. STALL_OAUTH_IDLE continues (~55 days). No provider write. Pre-upload path unchanged.

Older progress notes live in `docs/progress_archive.md`. Do not paste the archive back.
