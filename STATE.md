# STATE

2026-11-29T22:25:00Z (Run 1366)

After Run 1365. Added tools/assembly_spotcheck_assistant.py that runs assemble.py dry-run and surfaces gate / media_qa / ready_to_assemble / ffmpeg / export presence as a structured list with soft flags for HOLD_MEDIA / HOLD_FFMPEG / not ready / missing ffmpeg / export not present. Updated tools/spotcheck_suite.py to include the new assistant (now thirteen stages) and expanded flag keywords. Reduces recurring human assembly readiness verification minutes (labor map). Verified by re-fetch after push (full content present). STALL_OAUTH_IDLE continues (~51 days from ~2026-10-02, HIGH / INCREASINGLY_SUSPICIOUS after >40 days and 1300+ runs with published=0). No secrets polled, no dispatch, no live packet or media commits. Long stall remains the sole blocker; the only advancing action is the human OAuth step (three secrets + one execute=true dispatch). Pure inspection runs should be minimized. Prefer human progress or truly new unblocked capabilities that compound. Assembly spot-check assistance available for future videos.

2026-11-29T19:20:00Z (Run 1365)

After Run 1364. Added tools/vo_spotcheck_assistant.py that checks vo_session.md status and packet-relative Selected VO presence/size, and prints soft flags for missing session / placeholder / ready-to-record / missing take / tiny file. Updated tools/spotcheck_suite.py to include the new assistant (now twelve stages) and expanded flag keywords. Reduces recurring human narration / Selected VO review minutes (labor map). Verified by re-fetch after push (full content present). STALL_OAUTH_IDLE continues (~51 days from ~2026-10-02, HIGH / INCREASINGLY_SUSPICIOUS after >40 days and 1300+ runs with published=0). No secrets polled, no dispatch, no live packet or media commits. Long stall remains the sole blocker; the only advancing action is the human OAuth step (three secrets + one execute=true dispatch). Pure inspection runs should be minimized. Prefer human progress or truly new unblocked capabilities that compound. VO spot-check assistance available for future videos.

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
