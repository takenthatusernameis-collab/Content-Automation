# STATE

2026-12-29T13:30:00Z (Run 1507)

Added tools/metadata_priority_actions.py + contract: soft ranked list of top Metadata-stage actions from title/desc/tags presence, lengths, placeholders, tag count, and alignment flags. Reduces sequential check + decision labor on the Metadata stage (1–3 min) that feeds the publish path. Soft only; no invented metadata, no writes, no generation. Complements existing one-stop and labor plan. STALL_OAUTH_IDLE continues (~55 days).

2026-12-29T12:19:00Z (Run 1506)

Added tools/cards_priority_actions.py + contract: soft ranked list of top Cards-stage actions from assets.md planned cards, PNG presence/size, and status. Reduces sequential check + decision labor on the Cards / visuals stage (0–5 min) that feeds assembly. Soft only; no invented cards, no writes, no generation. Complements existing one-stop and labor plan. STALL_OAUTH_IDLE continues (~55 days).

2026-12-28T20:30:00Z (Run 1505)

Added tools/qa_priority_actions.py + contract: soft ranked list of top QA-stage actions from artifact status, selected-take presence, card PNG count, and export ftyp. Reduces sequential check + decision labor on the QA stage (2–5 min) that feeds assembly and publish. Soft only; no invented media or PASS, no writes. Complements existing one-stop and labor plan. STALL_OAUTH_IDLE continues (~55 days).

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
