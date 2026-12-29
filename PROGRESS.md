# PROGRESS

- Added tools/metadata_priority_actions.py and contract. Soft ranked action list aggregating title/desc/tags presence, lengths, placeholders, tag count, and alignment flags into top 3–5 next commands. Reduces sequential check + decision labor on the Metadata stage (~part of 1–3 min) that feeds the publish path for every future packet. Soft only; no invented metadata. Advances pre-upload readiness.

- Added tools/cards_priority_actions.py and contract. Soft ranked action list aggregating assets.md planned cards, PNG presence/size, and status into top 3–5 next commands. Reduces sequential check + decision labor on the Cards / visuals stage (~part of 0–5 min) that feeds assembly for every future packet. Soft only; no invented cards. Advances pre-upload readiness.

- Added tools/qa_priority_actions.py and contract. Soft ranked action list aggregating QA artifact status, selected-take presence, card PNG count, and export ftyp into top 3–5 next commands. Reduces sequential check + decision labor on the QA stage (~part of 2–5 min) that feeds assembly and publish for every future packet. Soft only; no invented media or PASS. Advances pre-upload readiness.

Updated: 2026-12-29T13:30:00Z (Run 1507)

## Latest measurable delta
- Added tools/metadata_priority_actions.py and metadata_priority_actions_contract.py. Soft ranked top actions from existing soft signals (presence, lengths, placeholders, alignment). No invented metadata, no writes. Reduces sequential decision labor on the Metadata stage (1–3 min) for every future packet.
- Videos published: 0. STALL_OAUTH_IDLE continues (~55 days). No provider write. Pre-upload path unchanged.

Older progress notes live in `docs/progress_archive.md`. Do not paste the archive back.
