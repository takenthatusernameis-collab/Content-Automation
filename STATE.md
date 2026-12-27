# STATE

2026-12-27T20:15:00Z (Run 1500)

Added tools/assembly_priority_actions.py + contract: soft ranked list of top assembly-stage actions from selected-take presence/size, cards signal, timeline/plan presence, and export/master status. Reduces sequential check + decision labor on the assembly stage (0–15 min). Soft only; no invented media, no writes, no ffmpeg execute. Complements existing one-stop and labor plan. STALL_OAUTH_IDLE continues (~54 days).

2026-12-27T17:25:00Z (Run 1499)

Added tools/narration_priority_actions.py + contract: soft ranked list of top narration-stage actions from script readiness, selected-take presence/size, and vo_session status. Reduces sequential check + decision labor on the highest-variance narration / Selected VO stage (0–30 min). Soft only; no invented audio, no writes, no TTS. Complements existing one-stop and labor plan. STALL_OAUTH_IDLE continues (~54 days).

2026-12-27T16:30:00Z (Run 1498)

Added tools/script_priority_actions.py + contract: soft ranked list of top script-stage actions from concrete flags and section length vs targets. Reduces sequential scan + decision labor on the highest recurring script stage (6–18 min). Soft only; no invented prose, no writes. Complements existing one-stop and scans. STALL_OAUTH_IDLE continues (~54 days).

2026-12-27T14:20:00Z (Run 1497)

Restored docs/labor_reduction_map.md from broken placeholder (created in Run 1496 follow-up) to a full soft table of remaining human minutes per stage, automation state, and notes on one-stop guides. File now >3000 bytes, contains required signals, and is parsed by highest_labor_stage.py / labor_estimates.py / tracking_integrity_check.py. Highest recurring stages remain narration/script/assembly; one-time OAuth is explicitly marked BLOCKED. No media, no secrets, no Q2 scaffolding. STALL_OAUTH_IDLE continues (~54 days).

2026-12-27T11:30:00Z (Run 1496)

After Run 1495. Added tools/timeline_one_stop_guide.py: a soft one-command guide that extracts key status from timeline.py --dry-run (or presence of timeline.md/assembly_plan.md), reports ready_to_assemble, VO presence, cards mapping, spoken/export estimates, clock, and flags (not_ready, vo_missing, cards_incomplete, missing_script, missing_plan), and prints a copy-paste readiness/spot-check checklist with guiding questions for presence/generation of timeline plan, technical quality (estimates match VO, continuous placements, no gaps), alignment with script and format.md, and human verification. Added tools/timeline_one_stop_guide_contract.py. Reduces sequential tool runs and decision labor on the Timeline / assembly planning stage (~1-3 min, part of assembly path) that improves cut accuracy and export readiness by delivering a complete starting package. Soft only; no invented cut lists, timings, or media, no writes, no API. Complements timeline.py, timeline_labor_action_plan.py, and timeline_spotcheck_assistant.py. Advances assembly readiness. Verified by local contract (fail-closed + help). STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-26T20:30:00Z (Run 1495)

After Run 1494. Added tools/end_screen_one_stop_guide.py: a soft one-command guide that extracts presence of end_screen_prep.md (or soft estimates from script.md WORDS), reports estimated total duration, end-window start (~20s reserve), CTA presence, and flags (missing_prep, short_script, no_cta, prep_no_suggestion), and prints a copy-paste readiness/spot-check checklist with guiding questions for presence/generation of end-screen prep, technical quality (window timing, clear lower-left/right for YouTube elements), CTA quality (assignment text, not generic subscribe), alignment with format.md and script, and human verification. Added tools/end_screen_one_stop_guide_contract.py. Reduces sequential tool runs and decision labor on the End-screen stage (~1-3 min, part of publish path) that improves viewer navigation and next-video conversion by delivering a complete starting package. Soft only; no invented timings, card text, or placements, no writes, no API. Complements end_screen_prep.py, end_screen_scan.py, and end_screen_suggest.py. Advances publish package readiness. Verified by local contract (fail-closed + help). STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-26T17:20:00Z (Run 1494)

After Run 1493. Added tools/chapters_one_stop_guide.py: a soft one-command guide that extracts presence and parsed timestamped lines from chapters.md or embedded in description/publish/metadata, reports count, first/last stamp, minimum gap, and flags (missing, no_0_00, short_gap_under_10s, too_few, short_title), and prints a copy-paste readiness/spot-check checklist with guiding questions for presence/generation of chapters, technical quality (0:00 first, >=10s gaps, valid increasing stamps), alignment quality (titles match script sections, clear/operational), and human verification. Added tools/chapters_one_stop_guide_contract.py. Reduces sequential tool runs and decision labor on the Chapters stage (~1-4 min, part of metadata/publish path) that improves viewer navigation by delivering a complete starting package. Soft only; no invented chapters or timestamps, no writes, no API. Complements chapters_generator.py, chapters_scan.py, and chapters_description_consistency.py. Advances publish package readiness. Verified by local contract (fail-closed + help). STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-26T16:20:00Z (Run 1493)

After Run 1492. Added tools/experiment_one_stop_guide.py: a soft one-command guide that extracts presence and key fields from experiment_baseline.json and/or experiment_decision.json, reports flags (missing, placeholder, invalid change/decision, non-numeric baseline, short reason, rejected source), and prints a copy-paste readiness/spot-check checklist with guiding questions for presence/generation of experiment artifacts, technical quality (allowed values, numeric baseline, documented source), decision quality (grounded reason), and human verification. Added tools/experiment_one_stop_guide_contract.py. Reduces sequential tool runs and decision labor on the Experiment decide stage (3–7 min) that feeds the improvement loop by delivering a complete starting package. Soft only; no invented baselines, decisions, or metrics, no writes, no API. Complements experiment_labor_action_plan.py and experiment_spotcheck_assistant.py. Advances post-publish readiness. Verified by local contract (fail-closed + help). STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
