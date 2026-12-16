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

For agents: Prefer small reusable unblocked improvements that reduce human minutes in docs/labor_reduction_map.md (now with assembly action plan) or improve reliability. Always verify actual file contents after claimed edits (not just docs or commit messages). Minimize pure inspection runs and status-tool banner polish while STALL_OAUTH_IDLE persists. Recent: assembly_labor_action_plan.py + contract locks the structured prioritized flags + actions for Master assembly / export stage (0-15 min); narration, cards, timeline, metadata, experiment, thumbnail, caption, script plans already cover other stages. Always verify code after claimed enhancements. Primary remains the human OAuth step.

See docs/HUMAN_PRIORITY.md and tools/human_next_action.py.


2026-12-16T04:30:00Z (Run 1443)
Added assembly_labor_action_plan.py + contract as new capability for Master assembly / export stage (prioritized missing_take/cards/ffmpeg/export flags + actions, 0-15 min). Updated labor map. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Primary remains the human OAuth step. Similar contracts for remaining stages are now largely covered.

2026-12-15T14:30:00Z (Run 1442)
Added narration_labor_action_plan.py + contract as new capability for Narration / Selected VO stage (prioritized missing_script/low_words/take_missing/session flags + actions, 0-30 min). Updated labor map. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Primary remains the human OAuth step. Similar contracts for remaining stages are now largely covered.

Older next actions live in `docs/next_archive.md`.

Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish.
