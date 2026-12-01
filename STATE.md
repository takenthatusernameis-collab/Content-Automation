# STATE

2026-12-01T01:26:00Z (Run 1373)

After Run 1372. Extracted duplicated STAGE_ESTIMATES + estimate_remaining logic from prioritized_spotcheck.py, review_dashboard.py, and human_review_priority.py into tools/labor_estimates.py (single source of truth). Refactored the three tools to import from it. Reduces future drift risk and maintenance cost when labor-map estimates or presence bonuses change. Does not invent content or write packet files. Verified by re-fetch after push (import present, full content correct). STALL_OAUTH_IDLE continues (~51 days from ~2026-10-02, HIGH / INCREASINGLY_SUSPICIOUS after >40 days and 1300+ runs with published=0). No secrets polled, no dispatch, no live packet or media commits. Long stall remains the sole blocker; the only advancing action is the human OAuth step (three secrets + one execute=true dispatch). Pure inspection runs should be minimized. Prefer human progress or truly new unblocked capabilities that compound. Shared estimates available; prioritized spotcheck and review dashboard continue to work from the common module.

2026-12-01T00:35:00Z (Run 1372)

After Run 1371. Added tools/prioritized_spotcheck.py that uses labor-map remaining-minutes estimates to run only the highest-priority spotcheck assistants (above threshold, capped) for a packet and prints their reports. Reduces recurring human scan + invocation overhead by skipping low-remaining or clean stages. Does not invent content or write packet files. Verified by re-fetch after push (full content present). STALL_OAUTH_IDLE continues (~51 days from ~2026-10-02, HIGH / INCREASINGLY_SUSPICIOUS after >40 days and 1300+ runs with published=0). No secrets polled, no dispatch, no live packet or media commits. Long stall remains the sole blocker; the only advancing action is the human OAuth step (three secrets + one execute=true dispatch). Pure inspection runs should be minimized. Prefer human progress or truly new unblocked capabilities that compound. Prioritized spotcheck available for future packets.

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
