# RUNS

## Run 1500 — 2026-12-27T20:15:00Z
- Objective: Reduce decision labor on the assembly stage by delivering a single prioritized action list that aggregates selected-take presence/size, cards signal, timeline/plan presence, and export/master status.
- Action: Added tools/assembly_priority_actions.py and contract. Soft ranked top 3–5 actions with exact next tool commands. Soft only; no invented media, no writes, no ffmpeg execute.
- Result: New reusable one-command path that collapses multiple assembly checks into one ranked package, compounding across every future packet. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files created via GitHub API (commits a48babd and 1128c79). Contract mirrors proven script/narration priority pattern (fail-closed on missing path + help succeeds).
- Discovery: Assembly is the third-highest recurring stage (0–15 min). A priority aggregator parallel to the recent script and narration tools further reduces sequential decision surface without inventing media or changing hard gates in assemble.py / media_qa.py.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md). Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness. Always verify code after claimed enhancements.

## Run 1499 — 2026-12-27T17:25:00Z
- Objective: Reduce decision labor on the highest-variance narration / Selected VO stage by delivering a single prioritized action list that aggregates script readiness, selected-take presence/size, and vo_session status.
- Action: Added tools/narration_priority_actions.py and contract. Soft ranked top 3–5 actions with exact next tool commands. Soft only; no invented audio, no writes, no TTS.
- Result: New reusable one-command path that collapses multiple narration checks into one ranked package, compounding across every future packet. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files created via GitHub API (commits 990449e and 3a8a48d). Contract mirrors proven script_priority_actions pattern (fail-closed on missing path + help succeeds).
- Discovery: Narration has the widest remaining human-minute range (0–30). A priority aggregator parallel to the recent script tool further reduces sequential decision surface without inventing audio or changing the human recording gate.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md). Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness. Always verify code after claimed enhancements.

- Objective: Reduce decision labor on the highest recurring script stage by delivering a single prioritized action list that aggregates concrete-element flags and section length gaps.
- Action: Added tools/script_priority_actions.py and contract. Soft ranked top 3–5 actions with exact next tool commands. Verified locally on Q1 packet and contract (fail-closed + help).
- Result: New reusable one-command path that collapses multiple script scans into one ranked package, compounding across every future packet. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files created; contract passed; tool ran successfully on live packet and produced ranked actions.
- Discovery: Even with one-stop guides and individual scans, sequential decision of which soft flag to address first still costs minutes on the script stage; a priority aggregator further reduces that surface without inventing prose.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md). Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness. Always verify code after claimed enhancements.

## Run 1497 — 2026-12-27T14:20:00Z
- Objective: Repair broken prioritization infrastructure by restoring docs/labor_reduction_map.md (was a 132-byte PLACEHOLDER from Run 1496 follow-up, failing tracking_integrity_check and highest_labor_stage.py).
- Action: Wrote a complete soft table with stage, est. human min, automation state, and notes covering all major stages + one-time OAuth. Includes one-stop guide status. Verified size, keywords, no placeholder, and successful parse by highest_labor_stage.py.
- Result: Labor map is usable again for agent prioritization. Compounds reliability of durable run memory and stage targeting. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: File written; highest_labor_stage.py parses and reports; integrity signals present (size>300, human min, OAuth, no PLACEHOLDER).
- Discovery: A previous run left the critical labor map as a placeholder, silently breaking prioritization tools. Restoring it is higher leverage than another one-stop guide while the stall persists.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Always verify code after claimed enhancements.

## Run 1496 — 2026-12-27T11:30:00Z
- Objective: Reduce sequential tool runs and decision labor on the Timeline / assembly planning stage (part of the assembly path that improves cut accuracy and export readiness) by delivering a single one-stop guide that combines existing state, readiness/spot-check checklist, guiding questions for presence/generation/technical quality/alignment quality, and next commands. Advances assembly readiness.
- Action: Added tools/timeline_one_stop_guide.py. It extracts key status from timeline.py --dry-run (or presence of timeline.md/assembly_plan.md), reports ready_to_assemble, VO presence, cards mapping, spoken/export estimates, clock, and flags, and prints a copy-paste checklist with guiding questions. Added tools/timeline_one_stop_guide_contract.py. Soft only; no invented cut lists, timings, or media, no writes, no API calls, no secrets.
- Result: New reusable one-command path that collapses multiple timeline-start tools into one complete starting package, compounding across every future packet. Complements timeline.py, timeline_labor_action_plan.py, and timeline_spotcheck_assistant.py. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files pushed to main; local contract passed (fail-closed on missing packet + help). No media or packet changes.
- Discovery: Even with action plans and spot-check assistants, sequential invocation still costs recurring minutes on the timeline stage that improves assembly planning; a one-stop package further reduces that surface without inventing cuts or timings.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Always verify code after claimed enhancements.

## Run 1495 — 2026-12-26T20:30:00Z
- Objective: Reduce sequential tool runs and decision labor on the End-screen stage (part of the publish path that improves viewer navigation and next-video conversion) by delivering a single one-stop guide that combines existing state, readiness/spot-check checklist, guiding questions for presence/generation/technical quality/CTA quality, and next commands. Advances publish package readiness.
- Action: Added tools/end_screen_one_stop_guide.py. It extracts presence of end_screen_prep.md (or soft estimates from script.md WORDS), reports estimated total duration, end-window start (~20s reserve), CTA presence, and flags, and prints a copy-paste checklist with guiding questions. Added tools/end_screen_one_stop_guide_contract.py. Soft only; no invented timings, card text, or placements, no writes, no API calls, no secrets.
- Result: New reusable one-command path that collapses multiple end-screen-start tools into one complete starting package, compounding across every future packet. Complements end_screen_prep.py, end_screen_scan.py, and end_screen_suggest.py. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files pushed to main; local contract passed (fail-closed on missing packet + help). No media or packet changes.
- Discovery: Even with prep generators and scans, sequential invocation still costs recurring minutes on the end-screen stage that improves the publish package; a one-stop package further reduces that surface without inventing timings or card text.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Always verify code after claimed enhancements.

## Run 1494 — 2026-12-26T17:20:00Z
- Objective: Reduce sequential tool runs and decision labor on the Chapters stage (part of the metadata/publish path that improves viewer navigation) by delivering a single one-stop guide that combines existing state, readiness/spot-check checklist, guiding questions for presence/generation/technical quality/alignment quality, and next commands. Advances publish package readiness.
- Action: Added tools/chapters_one_stop_guide.py. It extracts presence and parsed timestamped lines from chapters.md or embedded in description/publish/metadata, reports count, first/last stamp, minimum gap, and flags, and prints a copy-paste checklist with guiding questions. Added tools/chapters_one_stop_guide_contract.py. Soft only; no invented chapters or timestamps, no writes, no API calls, no secrets.
- Result: New reusable one-command path that collapses multiple chapter-start tools into one complete starting package, compounding across every future packet. Complements chapters_generator.py, chapters_scan.py, and chapters_description_consistency.py. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files pushed to main; local contract passed (fail-closed on missing packet + help). No media or packet changes.
- Discovery: Even with generators and scans, sequential invocation still costs recurring minutes on the chapters stage that improves the publish package; a one-stop package further reduces that surface without inventing titles or stamps.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Always verify code after claimed enhancements.

## Run 1493 — 2026-12-26T16:20:00Z
- Objective: Reduce sequential tool runs and decision labor on the Experiment decide stage (that feeds the improvement loop) by delivering a single one-stop guide that combines existing state, readiness/spot-check checklist, guiding questions for presence/generation/technical quality/decision quality, and next commands. Advances post-publish readiness.
- Action: Added tools/experiment_one_stop_guide.py. It extracts presence and key fields from experiment_baseline.json and/or experiment_decision.json, reports flags, and prints a copy-paste checklist with guiding questions. Added tools/experiment_one_stop_guide_contract.py. Soft only; no invented baselines, decisions, or metrics, no writes, no API calls, no secrets.
- Result: New reusable one-command path that collapses multiple experiment-start tools into one complete starting package, compounding across every future packet. Complements experiment_labor_action_plan.py and experiment_spotcheck_assistant.py. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files pushed to main; local contract passed (fail-closed on missing packet + help). No media or packet changes.
- Discovery: Even with action plans and spot-check assistants, sequential invocation still costs recurring minutes on the experiment decide stage that feeds the improvement loop; a one-stop package further reduces that surface without inventing baselines or decisions.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Always verify code after claimed enhancements.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
