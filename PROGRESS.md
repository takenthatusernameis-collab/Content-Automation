# PROGRESS

- Added tools/qa_priority_actions.py and contract. Soft ranked action list aggregating QA artifact status, selected-take presence, card PNG count, and export ftyp into top 3–5 next commands. Reduces sequential check + decision labor on the QA stage (~part of 2–5 min) that feeds assembly and publish for every future packet. Soft only; no invented media or PASS. Advances pre-upload readiness.

- Added tools/caption_priority_actions.py and contract. Soft ranked action list aggregating file presence, cue count, CPS, duration, line length, and gap flags into top 3–5 next commands. Reduces sequential check + decision labor on the captions stage (~part of 3–6 min) that feeds the publish path for every future packet. Soft only; no invented cues or timings. Advances pre-upload readiness.

- Added tools/experiment_priority_actions.py and contract. Soft ranked action list aggregating baseline/decision presence, placeholder flags, allowed change, numeric baseline, reason quality, and source quality into top 3–5 next commands. Reduces sequential check + decision labor on the experiment decide stage (~part of 3–7 min) that feeds the improvement loop for every future packet. Soft only; no invented baselines or decisions. Advances post-publish readiness.

Updated: 2026-12-28T20:30:00Z (Run 1505)

## Latest measurable delta
- Added tools/qa_priority_actions.py and qa_priority_actions_contract.py. Soft ranked top actions from existing soft signals (artifact status, take presence, card count, export ftyp). No invented media, no writes. Reduces sequential decision labor on the QA stage (2–5 min) for every future packet.
- Videos published: 0. STALL_OAUTH_IDLE continues (~55 days). No provider write. Pre-upload path unchanged.

Older progress notes live in `docs/progress_archive.md`. Do not paste the archive back.
