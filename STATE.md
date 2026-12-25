# STATE

2026-12-25T17:30:00Z (Run 1488)

After Run 1487. Added tools/assembly_one_stop_guide.py: a soft one-command guide that extracts selected VO presence/size, cards planned/present, ffmpeg availability, and export/master.mp4 status/size/header, prints a copy-paste readiness/spot-check checklist with guiding questions for VO+cards readiness, dry-run, execute conditions, master quality, and human verification. Added tools/assembly_one_stop_guide_contract.py. Reduces sequential tool runs and decision labor on the Master assembly / export stage (0–15 min) that feeds the publish path by delivering a complete starting package. Soft only; no invented media, no writes, no execute, no API. Complements assembly_full_check.py and assembly_labor_action_plan.py. Verified by local contract (fail-closed + help). STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-25T11:45:00Z (Run 1487)

After Run 1486. Added tools/narration_one_stop_guide.py: a soft one-command guide that extracts existing script presence/words, selected-take presence/size, and vo_session.md status, prints a copy-paste recording/spot-check checklist with guiding questions for script readiness, session card, recording quality (clarity/pace/delivery), correct placement, and human verification. Added tools/narration_one_stop_guide_contract.py. Reduces sequential tool runs and decision labor on the narration / Selected VO stage (0–30 min) that feeds the assembly path by delivering a complete starting package. Soft only; no invented audio, no writes, no TTS, no API. Complements narration_full_check.py and narration_labor_action_plan.py. Verified by file fetch after push. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-25T09:30:00Z (Run 1486)

After Run 1485. Added tools/caption_one_stop_guide.py: a soft one-command guide that extracts existing captions.srt cues if present, prints a copy-paste spot-check checklist with guiding questions for accuracy against script/VO, timing/readability, flagged issues, and human verification. Added tools/caption_one_stop_guide_contract.py. Reduces sequential tool runs and decision labor on the captions stage (3–6 min) that feeds the publish path by delivering a complete starting package. Soft only; no invented cues or timings, no writes, no API. Complements caption_full_check.py and caption_labor_action_plan.py. Verified by file fetch after push and local contract (fail-closed + help). STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-24T19:30:00Z (Run 1485)

After Run 1484. Added tools/post_publish_one_stop_guide.py: a soft one-command guide that extracts existing upload/feedback state, prints a copy-paste readiness checklist with guiding questions for observation window, baseline setup, and decision notes. Added tools/post_publish_one_stop_guide_contract.py. Reduces sequential tool runs and decision labor on the post-publish stage (3–8 min once an id exists) that feeds the experiment and optimization loop by delivering a complete starting package. Soft only; no invented IDs or metrics, no writes, no API. Complements post_publish_full_check.py and post_publish_labor_action_plan.py. Advances post-publish readiness without credentials. Verified by file fetch after push. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-24T16:30:00Z (Run 1484)

After Run 1483. Added tools/idea_one_stop_guide.py: a soft one-command guide that extracts existing idea fields, prints a copy-paste idea.md starter with per-field guiding questions, soft channel-alignment hints, and concrete-system notes. Added tools/idea_one_stop_guide_contract.py. Reduces sequential tool runs and decision labor on the idea stage (2–5 min) that feeds research and the highest-labor script stage by delivering a complete starting package. Soft only; no invented content, no writes, no API. Complements idea_full_check.py and idea_labor_action_plan.py. Verified by local contract (fail-closed + help) and file fetch after push. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-24T15:22:00Z (Run 1483)

After Run 1482. Added tools/research_one_stop_guide.py: a soft one-command guide that extracts idea context, existing claims, unfilled sources, groups claims by section, and prints a copy-paste research starter with source-filling questions and concrete-element notes. Added tools/research_one_stop_guide_contract.py. Reduces sequential tool runs and decision labor on the research stage (4–8 min) that feeds the highest-labor script stage by delivering a complete starting package. Soft only; no invented sources or claims, no writes, no API. Complements research_full_check.py and research_gap_filler.py. Verified by local contract (fail-closed + help). STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-24T10:15:00Z (Run 1482)

After Run 1481. Added tools/script_one_stop_guide.py: a soft one-command guide that extracts context, groups claims, prints a copy-paste draft skeleton with per-section word targets, expansion questions, and concrete-element placeholders. Added tools/script_one_stop_guide_contract.py. Reduces sequential tool runs and decision labor on the highest recurring script stage (6–18 min) by delivering a complete starting package. Soft only; no invented content, no writes, no API. Complements script_guided_draft_skeleton.py and script_draft_full_check.py. Verified by local contract (fail-closed + help) and sample packet run. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.


2026-12-24T08:21:00Z (Run 1481)

After Run 1480. Added tools/next_best_action.py: a packet-aware tool that calls labor_estimates.estimate_remaining(), surfaces only the single highest-remaining-minutes stage, and prints its recommended command (or the human OAuth step if none remain). Added tools/next_best_action_contract.py. Reduces "what next" decision labor across all stages by collapsing multi-tool inspection into one prioritized command. Soft only; no invented content, no writes, no API. Complements unified_full_check.py and unified_labor_action_plan.py. Verified by file fetch after push. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-23T18:16:56Z (Run 1480)

After Run 1479. Added tools/unified_full_check.py: a soft aggregator that discovers and runs every *_full_check.py on a packet, extracts flags and recommended nexts, prioritizes by estimated remaining minutes (higher first), summarizes flagged stages, and prints a soft total remaining minutes. Added tools/unified_full_check_contract.py. Reduces sequential full-check inspection labor across all stages (idea/research/script/narration/cards/assembly/metadata/thumbnail/caption/post-publish/etc.) by delivering one consolidated prioritized report. Soft only; no invented content, no writes, no API. Complements unified_labor_action_plan.py. Verified by local contract (fail-closed + help) and sample packet run. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
