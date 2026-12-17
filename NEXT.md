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

For agents: Prefer small reusable unblocked improvements that reduce human minutes in docs/labor_reduction_map.md (now with research stage + post-publish stage + minutes-weighted unified aggregator that also prints estimated remaining minutes for flagged stages) or improve reliability. Always verify actual file contents after claimed edits (not just docs or commit messages). Minimize pure inspection runs and status-tool banner polish while STALL_OAUTH_IDLE persists. Recent: post_publish_labor_action_plan.py added for post-upload stage; research_labor_action_plan.py for claim-sourcing. Individual stage plans already cover script, narration, cards, timeline, metadata, experiment, thumbnail, caption, assembly, research, post-publish. Always verify code after claimed enhancements. Primary remains the human OAuth step.

See docs/HUMAN_PRIORITY.md and tools/human_next_action.py.


2026-12-17T07:13:00Z (Run 1448)
Added post_publish_labor_action_plan.py + contract as new capability for post-publish / feedback stage (flags missing upload/feedback state or video id; surfaces next commands). Updated labor map. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step.

2026-12-16T12:20:00Z (Run 1447)
Added research_labor_action_plan.py + contract as new capability for research/claim-sourcing stage (flags missing files / unfilled sources; surfaces next commands). Updated labor map and unified minutes map. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish. Primary remains the human OAuth step.

Older next actions live in `docs/next_archive.md`.

Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish.
