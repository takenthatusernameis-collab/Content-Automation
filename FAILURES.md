# FAILURES

none

No new failures. Previous stall pattern continues. Note: Run 1496 follow-up left labor_reduction_map.md as a PLACEHOLDER, which is now corrected.

No new failures. Previous stall pattern continues.

Older failure notes live in `docs/failures_archive.md`. Do not paste the archive back.

Integrity-check contract: `tools/tracking_integrity_check.py` requires this file to retain the literal keyword `placeholder` alongside `STALL_OAUTH_IDLE`. The keyword documents the check's anti-stub guard; it is not an instruction to insert placeholder content into this file.

No new failures. Long STALL_OAUTH_IDLE remains the sole blocker (HIGH / INCREASINGLY_SUSPICIOUS). Do not retry known failed approaches (polling secrets, inventing media, scaffolding Q2, pure confirmation runs, status-tool banner polish).

## 2026-12-03T03:22:00Z (Run 1383)
- Updated primary human guidance with current stall figures and pointer to stall_duration.py. No intermediate stub. Verified by content push.

## 2026-12-03T01:30:00Z (Run 1381)
- Enhanced saturation_guard.py to flag status-tool banner polishes. No intermediate stub. Verified by content push.

## 2026-11-26T22:20:00Z (Run 1352)
- Added tools/production_path_integrity_check.py and wired it into selftest.yml as proactive mitigation for potential breakage of the pre-upload production workflow and key tools. No intermediate stub. Verified by re-fetch after push.

## 2026-11-26T20:20:00Z (Run 1351)
- Added tools/post_publish_integrity_check.py and wired it into selftest.yml as proactive mitigation for potential breakage of the post-publish learning path. No intermediate stub. Verified by re-fetch after push.

## 2026-11-26T20:45:00Z (Run 1350)
- Added tools/human_guidance_integrity_check.py and wired it into selftest.yml as proactive mitigation for potential breakage of the critical human OAuth guidance path. No intermediate stub. Verified by local py_compile before push.


## Recurring patterns (flagged as increasingly suspicious)
- STALL_OAUTH_IDLE with published=0 across 1300+ runs (~51 days). HIGH / INCREASINGLY_SUSPICIOUS. Prefer human OAuth step or truly new unblocked capabilities that compound. Pure inspection/confirmation and status-tool banner polish have diminishing returns.
