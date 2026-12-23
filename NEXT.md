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

For agents: Prefer small reusable unblocked improvements that reduce human minutes in docs/labor_reduction_map.md or improve reliability. Always verify actual file contents after claimed edits (not just docs or commit messages). Minimize pure inspection runs and status-tool banner polish while STALL_OAUTH_IDLE persists. Recent: added narration_full_check.py for combined script-word/selected-take/vo_session extraction, presence/size/status flags, summary, and next actions on the narration / Selected VO stage that feeds assembly. Individual stage plans cover idea, script, narration, cards, timeline, metadata, experiment, thumbnail, caption, assembly, research, post-publish, qa. Always verify code after claimed enhancements. Primary remains the human OAuth step.

See docs/HUMAN_PRIORITY.md and tools/human_next_action.py.


2026-12-23T14:40:00Z (Run 1478)
Added tools/narration_full_check.py and contract. Soft combined tool that extracts script presence and spoken word count, checks selected-take presence/size, reads vo_session status, flags common issues, summarizes, and recommends next tools. Reduces narration / Selected VO inspection labor that feeds the assembly path. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step. Always verify actual code after claimed enhancements.

2026-12-23T10:15:00Z (Run 1477)
Added tools/cards_full_check.py and contract. Soft combined tool that extracts planned cards from assets.md, checks presence/size/status, flags common issues, summarizes, and recommends next tools. Reduces cards / visuals inspection labor that feeds the assembly path. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step. Always verify actual code after claimed enhancements.

2026-12-23T07:25:00Z (Run 1476)
Added tools/assembly_full_check.py and contract. Soft combined tool that extracts selected VO, cards planned/present, export size/header, flags common issues, summarizes, and recommends next tools. Reduces Master assembly / export inspection labor that feeds the publish path. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step. Always verify actual code after claimed enhancements.

Older next actions live in `docs/next_archive.md`.

Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish.
