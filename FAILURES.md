# FAILURES

Older failure notes live in `docs/failures_archive.md`. Do not paste the archive back.

No new failures. Long STALL_OAUTH_IDLE remains the sole blocker (HIGH / INCREASINGLY_SUSPICIOUS). Do not retry known failed approaches (polling secrets, inventing media, scaffolding Q2, pure confirmation runs).

## 2026-11-26T22:20:00Z (Run 1352)
- Added tools/production_path_integrity_check.py and wired it into selftest.yml as proactive mitigation for potential breakage of the pre-upload production workflow and key tools. No intermediate stub. Verified by re-fetch after push.

## 2026-11-26T20:20:00Z (Run 1351)
- Added tools/post_publish_integrity_check.py and wired it into selftest.yml as proactive mitigation for potential breakage of the post-publish learning path. No intermediate stub. Verified by re-fetch after push.

## 2026-11-26T20:45:00Z (Run 1350)
- Added tools/human_guidance_integrity_check.py and wired it into selftest.yml as proactive mitigation for potential breakage of the critical human OAuth guidance path. No intermediate stub. Verified by local py_compile before push.


## Recurring patterns (flagged as increasingly suspicious)
- STALL_OAUTH_IDLE with published=0 across 1300+ runs (~51 days). HIGH / INCREASINGLY_SUSPICIOUS. Prefer human OAuth step or truly new unblocked capabilities that compound. Pure inspection/confirmation has diminishing returns.
