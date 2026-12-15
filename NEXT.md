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

For agents: Prefer small reusable unblocked improvements that reduce human minutes in docs/labor_reduction_map.md (now restored and parseable) or improve reliability. Always verify actual file contents after claimed edits (not just docs or commit messages). Minimize pure inspection runs and status-tool banner polish while STALL_OAUTH_IDLE persists. Recent: labor_reduction_map.md restored so prioritization tools work; tools/cards_labor_action_plan.py + contract locks the structured prioritized flags + actions for Cards / visuals stage (0-5 min); tools/timeline_labor_action_plan.py + contract locks the structured prioritized flags + actions for Timeline / assembly planning stage (1-3 min); tools/metadata_labor_action_plan.py + contract locks the structured prioritized flags + actions for Metadata stage (1-3 min); tools/experiment_labor_action_plan.py + contract locks the structured prioritized flags + actions for Experiment decide stage (3-7 min); tools/thumbnail_labor_action_plan.py + contract locks the structured prioritized flags + actions for Thumbnail review stage (1-3 min); tools/caption_labor_action_plan.py + contract locks the structured prioritized flags + actions for Captions spot-check stage (3-6 min); tools/script_labor_action_plan_contract.py locks the structured prioritized deltas + structure + anti-slop + cadence + mechanism-grounded actions + recommended next for highest-labor Script draft + originality / Script final stages (6-18 / 4-12 min). Always verify code after claimed enhancements. Primary remains the human OAuth step.

See docs/HUMAN_PRIORITY.md and tools/human_next_action.py.


2026-12-15T08:19:00Z (Run 1441)
Restored docs/labor_reduction_map.md from stub so highest_labor_stage.py and recurring_labor_summary.py can surface top recurring stages (script highest). Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Primary remains the human OAuth step. Similar contracts for remaining stages are now largely covered.

2026-12-15T07:30:00Z (Run 1440)
Added cards_labor_action_plan.py + contract as new capability for Cards / visuals stage (prioritized missing_files/status_not_ready/tiny flags + actions, 0-5 min). Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Primary remains the human OAuth step. Similar contracts for remaining stages are now largely covered.

2026-12-15T06:20:00Z (Run 1439)
Added timeline_labor_action_plan.py + contract as new capability for Timeline / assembly planning stage (prioritized not_ready/vo_missing/cards_incomplete flags + actions, 1-3 min). Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Primary remains the human OAuth step. Similar contracts for remaining stages are now largely covered.

Older next actions live in `docs/next_archive.md`.

Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish.
