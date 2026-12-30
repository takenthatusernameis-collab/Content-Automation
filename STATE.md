# STATE

2026-12-30T22:20:00Z (Run 1515)

Added tools/post_publish_labor_estimate.py + contract: soft remaining human-minutes estimate for post-publish / experiment stages. Inspects upload_state.json for video id, feedback/experiment artifact presence, and ranks incomplete stages by labor-map midpoints with matching priority-tool commands. Advances post-publish readiness (compounding once a real private video id exists). Soft only; no invented metrics, baselines, or IDs; no writes; no API. Complements packet_labor_estimate.py and post_publish_priority_actions.py. STALL_OAUTH_IDLE continues (~55 days).

2026-12-30T19:15:00Z (Run 1514)

Added tools/packet_labor_estimate.py + contract: soft remaining human-minutes estimate for a packet. Inspects stage artifact presence and ranks incomplete stages by midpoint minutes from labor_reduction_map.md, with matching priority-tool commands. Reduces sequential "how much work left / which stage costs the most" decision labor across packets (compounding for every future packet). Soft only; no invented content or media, no writes, no generation. Complements packet_priority_actions.py and highest_labor_stage.py. STALL_OAUTH_IDLE continues (~55 days).

2026-12-30T17:25:00Z (Run 1513)

Added tools/packet_priority_actions.py + contract: soft ranked cross-stage action list that aggregates presence signals across idea/script/research/narration/cards/timeline/captions/thumbnail/chapters/end-screen/metadata into top 3–5 next stage priority tools. Reduces sequential "which stage next?" decision labor on the full pre-upload path (compounding for every future packet). Soft only; no invented content or media, no writes, no generation. Complements individual stage priority tools. STALL_OAUTH_IDLE continues (~55 days).

2026-12-30T14:35:00Z (Run 1512)

Added tools/timeline_priority_actions.py + contract: soft ranked list of top Timeline-stage actions from dry-run status (ready_to_assemble, VO, cards, estimates), plan presence, and soft flags (missing_script, vo_missing, cards_incomplete, not_ready, missing_plan). Reduces sequential check + decision labor on the Timeline / assembly planning stage (1–3 min) that improves cut accuracy and export readiness. Soft only; no invented cuts or timings, no writes, no generation. Complements existing one-stop and labor plan. STALL_OAUTH_IDLE continues (~55 days).

2026-12-30T13:35:00Z (Run 1511)

Added tools/idea_priority_actions.py + contract: soft ranked list of top Idea-stage actions from presence, missing/short fields, and soft alignment flags (stall/system language, out-of-scope). Reduces sequential check + decision labor on the Idea stage (2–5 min) that feeds research and the highest-labor script stage. Soft only; no invented content or fields, no writes, no generation. Complements existing one-stop. STALL_OAUTH_IDLE continues (~55 days).

2026-12-29T21:20:00Z (Run 1510)

Added tools/chapters_priority_actions.py + contract: soft ranked list of top Chapters-stage actions from presence, stamp quality (0:00, gaps >=10s), count, title length, and soft flags (missing, no_0_00, short_gap, too_few, short_title). Reduces sequential check + decision labor on the Chapters stage (1–4 min) that improves viewer navigation. Soft only; no invented chapters or timestamps, no writes, no generation. Complements existing one-stop. STALL_OAUTH_IDLE continues (~55 days).

2026-12-29T18:20:00Z (Run 1509)

Added tools/end_screen_priority_actions.py + contract: soft ranked list of top End-screen-stage actions from prep/script presence, duration estimates, CTA signals, and soft flags (missing_prep, short_script, no_cta, weak_cta, missing_script). Reduces sequential check + decision labor on the End-screen stage (1–3 min) that improves viewer navigation and next-video conversion. Soft only; no invented timings or cards, no writes, no generation. Complements existing one-stop. STALL_OAUTH_IDLE continues (~55 days).

2026-12-29T17:20:00Z (Run 1508)

Added tools/thumbnail_priority_actions.py + contract: soft ranked list of top Thumbnail-stage actions from file presence, size, dimensions, aspect, and soft flags (missing/too_large/too_small/not_16_9/non_preferred/below_min/unreadable). Reduces sequential check + decision labor on the Thumbnail stage (1–3 min) that feeds the publish path. Soft only; no invented images, no writes, no generation. Complements existing one-stop and labor plan. STALL_OAUTH_IDLE continues (~55 days).

2026-12-29T13:30:00Z (Run 1507)

Added tools/metadata_priority_actions.py + contract: soft ranked list of top Metadata-stage actions from title/desc/tags presence, lengths, placeholders, tag count, and alignment flags. Reduces sequential check + decision labor on the Metadata stage (1–3 min) that feeds the publish path. Soft only; no invented metadata, no writes, no generation. Complements existing one-stop and labor plan. STALL_OAUTH_IDLE continues (~55 days).

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
