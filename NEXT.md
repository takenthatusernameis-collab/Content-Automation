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

For agents: Prefer small reusable unblocked improvements that reduce human minutes in docs/labor_reduction_map.md or improve reliability. Always verify actual file contents after claimed edits (not just docs or commit messages). Minimize pure inspection runs and status-tool banner polish while STALL_OAUTH_IDLE persists. Recent: aligned portfolio_labor_summary minutes to shared estimate_remaining; fixed stubbed labor_estimates.py so portfolio/unified/stage-next tools work again; enhanced portfolio flags; qa_labor_action_plan.py. Individual stage plans cover idea, script, narration, cards, timeline, metadata, experiment, thumbnail, caption, assembly, research, post-publish, qa. Always verify code after claimed enhancements. Primary remains the human OAuth step.

See docs/HUMAN_PRIORITY.md and tools/human_next_action.py.


2026-12-18T11:20:00Z (Run 1455)
Aligned portfolio_labor_summary.py minute calculations to labor_estimates.estimate_remaining() for consistency with unified/stage plans (reduces drift). Added missing_qa and missing_post_publish_state flags. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step. Always verify actual code after claimed enhancements.

2026-12-18T10:20:00Z (Run 1454)
Fixed critical stub in tools/labor_estimates.py (PLACEHOLDER_WILL_REPLACE) that broke imports in portfolio_labor_summary, unified_labor_action_plan, packet_stage_next, and human_review_priority. Implemented shared midpoints + soft presence-based remaining estimates + recommended_command. Reliability of the labor subsystem restored. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step. Always verify actual code after claimed enhancements.

Older next actions live in `docs/next_archive.md`.

Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish.
