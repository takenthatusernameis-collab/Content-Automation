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

For agents: Prefer small reusable unblocked improvements that reduce human minutes in docs/labor_reduction_map.md (now with qa stage + idea + research + post-publish + minutes-weighted unified aggregator + enhanced portfolio summary) or improve reliability. Always verify actual file contents after claimed edits (not just docs or commit messages). Minimize pure inspection runs and status-tool banner polish while STALL_OAUTH_IDLE persists. Recent: enhanced portfolio_labor_summary.py flags; qa_labor_action_plan.py for media QA interpretation; idea_labor_action_plan.py; post-publish weighting. Individual stage plans cover idea, script, narration, cards, timeline, metadata, experiment, thumbnail, caption, assembly, research, post-publish, qa. Always verify code after claimed enhancements. Primary remains the human OAuth step.

See docs/HUMAN_PRIORITY.md and tools/human_next_action.py.


2026-12-18T05:15:00Z (Run 1453)
Enhanced portfolio_labor_summary.py with additional lightweight flags (publish, captions, thumbnail, vo_session, experiment_prep) and STAGE_MINUTES mapping for better multi-packet estimates. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step.

2026-12-17T15:30:00Z (Run 1452)
Added portfolio_labor_summary.py + contract as new capability for portfolio-level remaining labor overview (scans videos/ packets, lightweight flags, estimated minutes aggregation, highest-effort first). Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step.

2026-12-17T10:15:00Z (Run 1451)
Added qa_labor_action_plan.py + contract as new capability for media QA / readiness stage (invokes media_qa, extracts FAILs, surfaces prioritized actions). Updated labor map and unified STAGE_MINUTES (qa ~3.5). Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step.

Older next actions live in `docs/next_archive.md`.

Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish.
