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

For agents: Prefer small reusable unblocked improvements that reduce human minutes in docs/labor_reduction_map.md or improve reliability. Always verify actual file contents after claimed edits (not just docs or commit messages). Minimize pure inspection runs and status-tool banner polish while STALL_OAUTH_IDLE persists. Recent: added assembly_priority_actions.py for ranked assembly fixes. Individual stage plans and full checks remain available. Always verify code after claimed enhancements. Primary remains the human OAuth step.

See docs/HUMAN_PRIORITY.md and tools/human_next_action.py.

Older next actions live in `docs/next_archive.md`.

Prefer truly new unblocked capabilities that reduce minutes in the labor map (esp. narration/script/assembly) or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step (python3 tools/oauth_complete_guide.py). Always verify code after claimed enhancements. New: assembly_priority_actions.py for ranked assembly fixes.

Prefer truly new unblocked capabilities that reduce minutes in the restored labor map (esp. narration/script/assembly) or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md). Always verify code/docs after claimed edits. Labor map parsers now work again.

Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish.

2026-12-27T20:15:00Z (Run 1500)

2026-12-27T17:25:00Z (Run 1499)

2026-12-27T16:30:00Z (Run 1498)

2026-12-27T14:20:00Z (Run 1497)

2026-12-27T11:30:00Z (Run 1496)
Added tools/timeline_one_stop_guide.py and contract. One-stop soft guide combining existing state, readiness/spot-check checklist with guiding questions for presence/generation/technical quality/alignment quality, and next commands. Reduces sequential runs on the Timeline / assembly planning stage that improves cut accuracy and export readiness. Soft only. Advances assembly readiness. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step. Always verify code after claimed enhancements.
