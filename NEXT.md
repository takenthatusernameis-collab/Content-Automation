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

For agents: Prefer small reusable unblocked improvements that reduce human minutes in docs/labor_reduction_map.md (now with research stage + minutes-weighted unified aggregator that also prints estimated remaining minutes for flagged stages) or improve reliability. Always verify actual file contents after claimed edits (not just docs or commit messages). Minimize pure inspection runs and status-tool banner polish while STALL_OAUTH_IDLE persists. Recent: research_labor_action_plan.py added for claim-sourcing stage; unified now includes it. Individual stage plans already cover script, narration, cards, timeline, metadata, experiment, thumbnail, caption, assembly, research. Always verify code after claimed enhancements. Primary remains the human OAuth step.

See docs/HUMAN_PRIORITY.md and tools/human_next_action.py.


2026-12-16T12:20:00Z (Run 1447)
Added research_labor_action_plan.py + contract as new capability for research/claim-sourcing stage (flags missing files / unfilled sources; surfaces next commands). Updated labor map and unified minutes map. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Primary remains the human OAuth step.

2026-12-16T09:18:00Z (Run 1446)
Enhanced unified_labor_action_plan.py to print soft estimated total remaining minutes (sum of midpoints for flagged stages) and updated its contract. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Primary remains the human OAuth step.

2026-12-16T08:20:00Z (Run 1445)
Enhanced unified_labor_action_plan.py to weight action prioritization by estimated remaining minutes from the labor map (higher-minute stages first). Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Primary remains the human OAuth step.

2026-12-16T06:20:00Z (Run 1444)
Added unified_labor_action_plan.py + contract as new capability for cross-stage aggregation (discovers and summarizes all labor action plans into one prioritized view). Updated labor map. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Primary remains the human OAuth step. Individual stage contracts remain covered.

Older next actions live in `docs/next_archive.md`.

Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish.
