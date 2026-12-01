## Run 1376 — 2026-12-01T23:23:00Z
- Objective: Reduce rediscovery of the critical system next action (OAuth stall) during packet-level human reviews.
- Action: Enhanced tools/review_dashboard.py with a prominent SYSTEM NEXT ACTION banner printed at the top. Explicitly lists the three secrets, dispatch command, start tools (human_next_action.py / oauth_complete_guide.py), and 10–20 minute estimate. Soft informational only. Does not invent content or call YouTube. Verified by re-fetch after push (banner text present and correct).
- Result: When a human runs the review dashboard for a packet, the critical path blocker is immediately visible above the stage estimates. Estimated small reduction in wasted minutes spent rediscovering the system-level next action. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: post-push get_file_contents confirms the new banner section and exact wording.
- Discovery: Packet review tools can usefully surface the system-level blocker without adding another status tool, reducing context-switching.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection. Always verify code after claimed enhancements. Review dashboard now surfaces critical path.

## Run 1375 — 2026-12-01T20:25:00Z
- Objective: Further improve accuracy of labor-map remaining-minutes estimates by detecting actual media files so prioritization focuses even better after materialize.
- Action: Enhanced tools/labor_estimates.py with has_selected_vo() and has_card_pngs() helpers. Higher presence bonuses: narration if Selected VO present → 0.9 (else session/origin 0.6), cards if PNGs → 0.8 (else assets.md 0.4), captions if captions.srt → 0.7 (else captions.md 0.3), thumbnail optional PNG → 0.7. Soft estimates only. Does not invent content or write packet files. Verified by re-fetch after push (full content correct, new helpers present).
- Result: Remaining-minutes estimates drop further when media is on disk. Prioritized_spotcheck, review_dashboard, and human_review_priority will surface more accurate high-priority stages. Estimated additional small reduction in wasted review minutes for prepared/materialized packets. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~51 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: post-push get_file_contents confirms new functions and conditional higher bonuses in estimate_remaining.
- Discovery: Distinguishing prepared briefs from actual media files (gitignored but present on gate) yields better soft estimates without full content scans.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1300+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection. Always verify code after claimed enhancements. Shared labor estimates now media-aware.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
