# STATE

2026-12-31T15:25:00Z (Run 1517)

Added tools/high_labor_full_check.py + contract: soft combined status summary for the four highest recurring labor stages (script, research, narration, assembly). Inspects presence and simple signals, ranks by labor-map midpoints, and surfaces the single highest-leverage next tool. Reduces multi-tool sequential inspection labor on the most expensive stages (compounding for every future packet). Soft only; no invented content or media, no writes, no generation. Complements high_labor_priority_actions.py (ranked list) and individual stage tools. STALL_OAUTH_IDLE continues (~55 days).

2026-12-31T14:40:00Z (Run 1516)

Added tools/high_labor_priority_actions.py + contract: soft ranked priority list focused on the four highest recurring labor stages (script ~12 min, narration ~15 min, assembly ~7.5 min, research ~6 min). Inspects presence signals and ranks incomplete ones by labor-map midpoints with matching priority-tool commands. Reduces sequential "which expensive stage next?" decision labor across packets (compounding for every future packet). Soft only; no invented content or media, no writes, no generation. Complements packet_priority_actions.py (all stages) and packet_labor_estimate.py (minutes ranking). STALL_OAUTH_IDLE continues (~55 days).

2026-12-30T22:20:00Z (Run 1515)

Added tools/post_publish_labor_estimate.py + contract: soft remaining human-minutes estimate for post-publish / experiment stages. Inspects upload_state.json for video id, feedback/experiment artifact presence, and ranks incomplete stages by labor-map midpoints with matching priority-tool commands. Advances post-publish readiness (compounding once a real private video id exists). Soft only; no invented metrics, baselines, or IDs; no writes; no API. Complements packet_labor_estimate.py and post_publish_priority_actions.py. STALL_OAUTH_IDLE continues (~55 days).

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
