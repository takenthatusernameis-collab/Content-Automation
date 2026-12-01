# STATE

2026-12-01T00:35:00Z (Run 1372)

After Run 1371. Added tools/prioritized_spotcheck.py that uses labor-map remaining-minutes estimates to run only the highest-priority spotcheck assistants (above threshold, capped) for a packet and prints their reports. Reduces recurring human scan + invocation overhead by skipping low-remaining or clean stages. Does not invent content or write packet files. Verified by re-fetch after push (full content present). STALL_OAUTH_IDLE continues (~51 days from ~2026-10-02, HIGH / INCREASINGLY_SUSPICIOUS after >40 days and 1300+ runs with published=0). No secrets polled, no dispatch, no live packet or media commits. Long stall remains the sole blocker; the only advancing action is the human OAuth step (three secrets + one execute=true dispatch). Pure inspection runs should be minimized. Prefer human progress or truly new unblocked capabilities that compound. Prioritized spotcheck available for future packets.

2026-12-01T00:30:00Z (Run 1371)

After Run 1370. Added tools/review_dashboard.py that combines labor-map remaining-minutes estimates with suggested spotcheck commands for the highest-remaining stages, printing a single prioritized dashboard. Reduces recurring human decision + invocation overhead on which stages to review next and how to surface their soft flags. Does not invent content or write packet files. Verified by re-fetch after push (full content present). STALL_OAUTH_IDLE continues (~51 days from ~2026-10-02, HIGH / INCREASINGLY_SUSPICIOUS after >40 days and 1300+ runs with published=0). No secrets polled, no dispatch, no live packet or media commits. Long stall remains the sole blocker; the only advancing action is the human OAuth step (three secrets + one execute=true dispatch). Pure inspection runs should be minimized. Prefer human progress or truly new unblocked capabilities that compound. Review dashboard available for future packets.

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
