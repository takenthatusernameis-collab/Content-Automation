# STATE

2026-12-01T00:30:00Z (Run 1371)

After Run 1370. Added tools/review_dashboard.py that combines labor-map remaining-minutes estimates with suggested spotcheck commands for the highest-remaining stages, printing a single prioritized dashboard. Reduces recurring human decision + invocation overhead on which stages to review next and how to surface their soft flags. Does not invent content or write packet files. Verified by re-fetch after push (full content present). STALL_OAUTH_IDLE continues (~51 days from ~2026-10-02, HIGH / INCREASINGLY_SUSPICIOUS after >40 days and 1300+ runs with published=0). No secrets polled, no dispatch, no live packet or media commits. Long stall remains the sole blocker; the only advancing action is the human OAuth step (three secrets + one execute=true dispatch). Pure inspection runs should be minimized. Prefer human progress or truly new unblocked capabilities that compound. Review dashboard available for future packets.

2026-11-30T19:25:00Z (Run 1370)

After Run 1369. Added tools/human_review_priority.py that estimates remaining human review minutes per stage for a packet (based on labor map midpoints + simple file-presence bonuses) and prints a prioritized list (highest remaining first). Reduces recurring human decision overhead on which stages still need attention before or after running the spotcheck suite. Does not invent content or write packet files. Verified by local test on sample packet structure and re-fetch after push (full content present). STALL_OAUTH_IDLE continues (~51 days from ~2026-10-02, HIGH / INCREASINGLY_SUSPICIOUS after >40 days and 1300+ runs with published=0). No secrets polled, no dispatch, no live packet or media commits. Long stall remains the sole blocker; the only advancing action is the human OAuth step (three secrets + one execute=true dispatch). Pure inspection runs should be minimized. Prefer human progress or truly new unblocked capabilities that compound. Human review priority estimator available for future packets.

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
