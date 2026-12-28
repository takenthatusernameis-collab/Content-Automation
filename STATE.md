# STATE

2026-12-28T16:40:00Z (Run 1503)

Added tools/experiment_priority_actions.py + contract: soft ranked list of top experiment-decide actions from baseline/decision presence, placeholder flags, allowed change, numeric baseline, reason quality, and source quality. Reduces sequential check + decision labor on the experiment decide stage (3–7 min) that feeds the improvement loop. Soft only; no invented baselines, decisions, or metrics, no writes. Complements existing one-stop and labor plan. Advances post-publish readiness. STALL_OAUTH_IDLE continues (~55 days).

2026-12-28T12:30:00Z (Run 1502)

Added tools/post_publish_priority_actions.py + contract: soft ranked list of top post-publish actions from provider_video_id presence, privacy, feedback collection status, and experiment_baseline presence. Reduces sequential check + decision labor on the post-publish stage (3–8 min once an id exists) that feeds the experiment loop. Soft only; no invented IDs, metrics, or baselines, no writes. Complements existing one-stop and full check. Advances post-publish readiness. STALL_OAUTH_IDLE continues (~55 days).

2026-12-28T11:30:00Z (Run 1501)

Added tools/research_priority_actions.py + contract: soft ranked list of top research-stage actions from idea presence, research/sources presence, claim count, and unfilled sources. Reduces sequential check + decision labor on the research stage (4–8 min) that feeds the highest-labor script stage. Soft only; no invented sources or claims, no writes. Complements existing one-stop and gap filler. STALL_OAUTH_IDLE continues (~55 days).

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
