# STATE

2026-12-01T23:23:00Z (Run 1376)

After Run 1375. Enhanced tools/review_dashboard.py with a prominent SYSTEM NEXT ACTION banner at the top of the packet review dashboard. Surfaces the critical OAuth stall (three secrets + one execute=true dispatch) and estimated 10–20 human minutes so that during packet-level review a human immediately sees the system-level blocker. Soft informational only; no invented content, no secrets polled, no dispatch. Verified by re-fetch after push (banner text present). STALL_OAUTH_IDLE continues (~51 days from ~2026-10-02, HIGH / INCREASINGLY_SUSPICIOUS after >40 days and 1300+ runs with published=0). No live packet or media commits. Long stall remains the sole blocker; the only advancing action is the human OAuth step. Pure inspection runs should be minimized. Prefer human progress or truly new unblocked capabilities that compound. Review dashboard now reduces rediscovery of the critical path during packet reviews.

2026-12-01T20:25:00Z (Run 1375)

After Run 1374. Enhanced tools/labor_estimates.py with higher presence bonuses when actual media files exist: Selected VO (has_selected_vo → 0.9), card PNGs (has_card_pngs → 0.8), captions.srt (→ 0.7), and optional thumbnail PNG. Session/origin and brief files still give lower bonuses. Improves accuracy of remaining-minutes estimates used by prioritized_spotcheck.py, review_dashboard.py, and human_review_priority.py especially after materialize. Soft estimates only; no invented content or packet writes. Verified by re-fetch after push (full content correct, new helpers and higher bonuses present). STALL_OAUTH_IDLE continues (~51 days from ~2026-10-02, HIGH / INCREASINGLY_SUSPICIOUS after >40 days and 1300+ runs with published=0). No secrets polled, no dispatch, no live packet or media commits. Long stall remains the sole blocker; the only advancing action is the human OAuth step (three secrets + one execute=true dispatch). Pure inspection runs should be minimized. Prefer human progress or truly new unblocked capabilities that compound. Shared estimates now media-aware.

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
