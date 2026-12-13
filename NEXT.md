# NEXT

Active lock: STALL_OAUTH_IDLE — human OAuth step only. Do not poll, inspect, or attempt to auto-create OAuth secrets.

Primary next action (human only): Set the three YouTube OAuth secrets and dispatch once.

```bash
python3 tools/oauth_complete_guide.py
# or
python3 tools/human_starter.py
```

Then:
```bash
gh secret set YOUTUBE_CLIENT_ID --repo takenthatusernameis-collab/Content-Automation
gh secret set YOUTUBE_CLIENT_SECRET --repo takenthatusernameis-collab/Content-Automation
gh secret set YOUTUBE_REFRESH_TOKEN --repo takenthatusernameis-collab/Content-Automation
gh workflow dispatch youtube-production.yml --repo takenthatusernameis-collab/Content-Automation -f execute=true -f collect_feedback=false
```

Do not poll secrets. Do not rematerialize media if already present. Do not scaffold Q2.

After private video id appears: `python3 tools/post_publish_path_ready.py` then follow docs/q1_post_publish_prep.md and tools/after_upload_steps.py.

For agents: Prefer small reusable unblocked improvements that reduce human minutes in docs/labor_reduction_map.md or improve reliability. Always verify actual file contents after claimed edits (not just docs or commit messages). Minimize pure inspection runs and status-tool banner polish while STALL_OAUTH_IDLE persists. Recent: tools/timeline_spotcheck_assistant_contract.py locks the structured ready_to_assemble / VO / cards / estimates + soft flags for Timeline / assembly planning stage (1-3 min); tools/assets_spotcheck_assistant_contract.py locks the structured planned cards + presence/status soft flags for Cards / visuals stage (0-5 min); tools/metadata_spotcheck_assistant_contract.py locks the structured title/desc/tags + soft flags for Metadata stage (1-3 min); tools/research_spotcheck_assistant_contract.py locks the structured status / sources / facts + soft flags for Research / idea lock (2-8 min); tools/quality_spotcheck_assistant_contract.py locks the structured word band / anti-slop / mechanism / concrete + soft flags for Script draft + originality (6-18 min); tools/experiment_spotcheck_assistant_contract.py locks the structured baseline/decision + soft flags for Experiment decide (3-7 min); tools/script_expand_spotcheck_assistant_contract.py locks the structured section bands + spoken-words comment + soft flags for Script final/expand (4-12 min); tools/script_spotcheck_assistant_contract.py locks the structured section list + soft flags for Script draft/final (6-18 / 4-12 min); tools/thumbnail_spotcheck_assistant_contract.py locks the structured file/dimensions/soft flags for Thumbnail review (1-3 min); tools/caption_spotcheck_assistant_contract.py locks the structured cue list + soft flags for Captions spot-check (3-6 min); tools/script_full_review_coach_contract.py locks the consolidated expansion+quality full review coach for highest-labor script stages; tools/draft_expansion_coach_contract.py locks the progress+checklist expansion coach for highest-labor script stages; tools/draft_expansion_planner_contract.py locks the precise-delta expansion planner for highest-labor script stages; tools/script_stage_next_contract.py locks the script stage next recommender; tools/review_dashboard_contract.py locks the review dashboard; tools/human_review_priority_contract.py locks the prioritization estimator; tools/packet_stage_next.py provides the single recommended next for the highest remaining labor stage on any packet (reuses labor_estimates + recommended_command); tools/packet_stage_next_contract.py locks its reliability; tools/vo_spotcheck_assistant_contract.py now locks the narration spot-check that is currently the top remaining stage on the Q1 sample; tools/script_stage_next.py remains for script stages. Always verify code after claimed enhancements. Primary remains the human OAuth step.

See docs/HUMAN_PRIORITY.md and tools/human_next_action.py.


2026-12-13T02:20:00Z (Run 1428)
Added assets_spotcheck_assistant_contract.py reliability lock for Cards / visuals stage (planned cards + presence/status soft flags, 0-5 min). Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Primary remains the human OAuth step.

2026-12-12T12:00:00Z (Run 1427)
Added metadata_spotcheck_assistant_contract.py reliability lock for Metadata stage (title/desc/tags + soft flags, 1-3 min). Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Primary remains the human OAuth step.

2026-12-12T06:45:00Z (Run 1426)
Added research_spotcheck_assistant_contract.py reliability lock for Research / idea lock stage. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Primary remains the human OAuth step.

Older next actions live in `docs/next_archive.md`.

Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish.

2026-12-12T05:30:00Z (Run 1425)
Added quality_spotcheck_assistant_contract.py reliability lock for high-labor Script draft + originality stage. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Primary remains the human OAuth step.

2026-12-12T06:20:00Z (Run 1424)
Added experiment_spotcheck_assistant_contract.py reliability lock for Experiment decide stage. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Primary remains the human OAuth step.

2026-12-12T02:15:00Z (Run 1423)
Added script_expand_spotcheck_assistant_contract.py reliability lock for high-labor script expand stage. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Primary remains the human OAuth step.

2026-12-13T06:30:00Z (Run 1429)
Added timeline_spotcheck_assistant_contract.py reliability lock for Timeline / assembly planning stage (ready_to_assemble / VO / cards / estimates + soft flags, 1-3 min). Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Primary remains the human OAuth step. Remaining similar: assembly_spotcheck_assistant_contract.py, media_qa_spotcheck_assistant_contract.py, studio_pin_end_screen_spotcheck_assistant_contract.py, packet_completeness_assistant_contract.py.
