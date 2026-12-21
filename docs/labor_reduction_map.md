# Labor reduction map

Current estimates of remaining recurring human minutes per video (after Q1 media is materialized). One-time OAuth is excluded from ranking. Updated 2026-12-21 (Run 1469).

All listed stages now have a soft prioritized labor-action-plan tool + contract that consolidates flags into concrete actions + recommended next commands. These reduce free-form inspection; they do not invent content or bypass hard gates.

**Unified view:** `python3 tools/unified_labor_action_plan.py PACKET` runs all stage plans (including idea, research, post-publish, and qa) and aggregates the highest-priority soft flags + actions into one report. Prioritization weights stages by estimated remaining minutes (higher first) and prints a soft estimated total remaining minutes for flagged stages, further reducing sequential inspection and decision labor.

**Portfolio view:** `python3 tools/portfolio_labor_summary.py` (or with `--videos PATH`) scans packet directories under videos/ (excluding _template), applies lightweight presence flags (including publish/captions/thumbnail/vo_session/experiment_prep/qa/post-publish in addition to core idea/script/research/vo/cards/export), estimates remaining minutes via shared `labor_estimates.estimate_remaining()` for consistency, and surfaces highest-effort packets first (with top stages). Soft only. Use for multi-packet planning once the queue grows; fall back to unified or stage-specific plans for detail. Updated Run 1455.

| Stage | Est. human min | Automation state | Notes |
|-------|----------------|------------------|-------|
| Script draft + originality / Script final | 6–18 / 4–12 | action plan available | Highest recurring. script_labor_action_plan.py consolidates word-band deltas, structure, anti-slop, cadence + mechanism-grounded checklists. script_concrete_elements_scan.py + concrete_gap_filler.py surface originality flags. Run 1460: concrete-element patterns and flag logic centralized in tools/concrete_elements.py so the three tools stay in sync (eliminates drift risk). Run 1462: script_outline_from_sources.py turns idea + research claims into a soft outline skeleton with concrete-element placeholders, reducing blank-page start. Run 1463: script_claim_mapper.py maps extracted claims to suggested outline sections with non-invented notes, reducing claim-to-structure mapping. Run 1464: script_claim_expander.py groups mapped claims by section and prints mechanism-grounded expansion notes, reducing claim-to-draft transfer and expansion. Run 1465: script_draft_skeleton_from_claims.py prints a copy-pasteable draft.md skeleton with claims pre-placed as bullets under matching sections plus notes and placeholders, further reducing transfer and blank-page labor. Run 1466: script_section_word_targets.py prints soft per-section word ranges grounded in format.md, reducing length-decision labor when expanding the skeleton. Run 1467: script_guided_draft_skeleton.py combines the claim-placed skeleton with embedded word-range targets in one output, further collapsing sequential decisions. Run 1468: script_section_expansion_guide.py prints per-section targets + claims + notes + guiding questions, reducing "what to expand and how far" decisions. Run 1469: script_draft_progress_checker.py parses draft.md WORDS sections, counts words vs targets, flags unused claims, and prints guiding questions for short sections, reducing mid-draft checking and expansion-decision labor. |
| Idea / topic selection | 2–5 | action plan available | idea_labor_action_plan.py flags missing idea.md or incomplete/short fields (topic/problem/mechanism) and surfaces next_topic / apply_idea / spotcheck next steps. Soft only. Feeds research + script. |
| Research / claim sourcing | 4–8 | action plan available | research_labor_action_plan.py flags missing research.md/sources.md, unfilled Source columns, and surfaces claim_table / package / scan next steps. Soft only. Run 1461: research_gap_filler.py surfaces specific unfilled Source rows + ready commands, further reducing inspection. |
| Post-publish / feedback | 3–8 (once id exists) | action plan available | post_publish_labor_action_plan.py flags missing upload_state.json/feedback_state.json or absent provider_video_id and surfaces after_upload_steps / path_ready / experiment next steps. Soft only. |
| Media QA / readiness | 2–5 | action plan available | qa_labor_action_plan.py invokes media_qa.py, extracts FAIL checks, and surfaces prioritized actions for VO/cards/export. Soft only. |
| Captions spot-check | 3–6 | action plan available | caption_labor_action_plan.py flags timing, length, overlap, empty cues. |
| Experiment decide | 3–7 | action plan available | experiment_labor_action_plan.py surfaces baseline/decision readiness after real metrics exist. |
| Thumbnail review | 1–3 | action plan available | thumbnail_labor_action_plan.py (or equivalent spotcheck) for visual + text checks. |
| Metadata | 1–3 | action plan available | metadata_labor_action_plan.py checks title/desc/tags presence, lengths, placeholders, counts. |
| Timeline / assembly planning | 1–3 | action plan available | timeline_labor_action_plan.py runs dry-run and prioritizes not_ready / vo_missing / cards_incomplete. |
| Cards / visuals | 0–5 | action plan available | cards_labor_action_plan.py parses assets.md + local PNG presence/size/status. |
| Narration / Selected VO | 0–30 | action plan available | narration_labor_action_plan.py checks script/words, selected take under packet vo/, vo_session.md status. |
| Master assembly / export | 0–15 | action plan available | assembly_labor_action_plan.py checks take/cards/ffmpeg/export signals + soft ready proxy. |
| Upload / publish | 5 (one-time setup) | READY_FOR_CREDENTIAL | Blocked on three GitHub Actions secrets + single execute=true dispatch. Not recurring per video after first. |

**Primary remaining human step (one-time):** Set YOUTUBE_CLIENT_ID, YOUTUBE_CLIENT_SECRET, YOUTUBE_REFRESH_TOKEN then dispatch youtube-production.yml with execute=true. See tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md.

After first private video id: follow docs/q1_post_publish_prep.md and tools/post_publish_path_ready.py.

This map is soft and informational. Actual minutes vary. Prefer tools over free-form inspection. Do not invent content or poll secrets.
