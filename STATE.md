# STATE

2026-12-26T12:15:00Z (Run 1491)

After Run 1490. Added tools/metadata_one_stop_guide.py: a soft one-command guide that extracts title/description/tags from metadata_bundle.md or titles.md/description.md/tags.md, reports presence, lengths, placeholder status, tag count, and soft channel-alignment flags, and prints a copy-paste readiness/spot-check checklist with guiding questions for presence/generation, technical quality (length/completeness), sensory/channel quality (voice, clarity, alignment), and human verification. Added tools/metadata_one_stop_guide_contract.py. Reduces sequential tool runs and decision labor on the Metadata stage (1–3 min) that feeds the publish path by delivering a complete starting package. Soft only; no invented metadata, no writes, no generation, no API. Complements metadata_full_check.py and metadata_labor_action_plan.py. Verified by local contract (fail-closed + help). STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-25T19:30:00Z (Run 1490)

After Run 1489. Added tools/thumbnail_one_stop_guide.py: a soft one-command guide that extracts thumbnail file presence, size, dimensions, aspect, mode, and flags (missing/too_large/too_small/not_16_9/non_preferred/below_min/unreadable), prints a copy-paste readiness/spot-check checklist with guiding questions for presence/generation, technical quality (size/aspect/dimensions), sensory quality (text/contrast/clarity), and human verification. Added tools/thumbnail_one_stop_guide_contract.py. Reduces sequential tool runs and decision labor on the Thumbnail stage (1–3 min) that feeds the publish path by delivering a complete starting package. Soft only; no invented images, no writes, no generation, no API. Complements thumbnail_full_check.py and thumbnail_labor_action_plan.py. Verified by local contract (fail-closed + help). STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
