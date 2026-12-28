# STATE

2026-12-28T20:30:00Z (Run 1505)

Added tools/qa_priority_actions.py + contract: soft ranked list of top QA-stage actions from artifact status, selected-take presence, card PNG count, and export ftyp. Reduces sequential check + decision labor on the QA stage (2–5 min) that feeds assembly and publish. Soft only; no invented media or PASS, no writes. Complements existing one-stop and labor plan. STALL_OAUTH_IDLE continues (~55 days).

2026-12-28T17:30:00Z (Run 1504)

Added tools/caption_priority_actions.py + contract: soft ranked list of top caption-stage actions from file presence, cue count, CPS, duration, line length, and gap flags. Reduces sequential check + decision labor on the captions stage (3–6 min) that feeds the publish path. Soft only; no invented cues or timings, no writes. Complements existing one-stop and labor plan. STALL_OAUTH_IDLE continues (~55 days).

2026-12-28T16:40:00Z (Run 1503)

Added tools/experiment_priority_actions.py + contract: soft ranked list of top experiment-decide actions from baseline/decision presence, placeholder flags, allowed change, numeric baseline, reason quality, and source quality. Reduces sequential check + decision labor on the experiment decide stage (3–7 min) that feeds the improvement loop. Soft only; no invented baselines, decisions, or metrics, no writes. Complements existing one-stop and labor plan. Advances post-publish readiness. STALL_OAUTH_IDLE continues (~55 days).

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
