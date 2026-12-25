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

For agents: Prefer small reusable unblocked improvements that reduce human minutes in docs/labor_reduction_map.md or improve reliability. Always verify actual file contents after claimed edits (not just docs or commit messages). Minimize pure inspection runs and status-tool banner polish while STALL_OAUTH_IDLE persists. Recent: added assembly_one_stop_guide.py for Master assembly / export stage starter. Individual stage plans and full checks remain available. Always verify code after claimed enhancements. Primary remains the human OAuth step.

See docs/HUMAN_PRIORITY.md and tools/human_next_action.py.



2026-12-25T17:30:00Z (Run 1488)
Added tools/assembly_one_stop_guide.py and contract. One-stop soft guide combining existing state, readiness/spot-check checklist with guiding questions for VO+cards readiness/dry-run/execute/quality, and next commands. Reduces sequential runs on the Master assembly / export stage that feeds the publish path. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step. Always verify actual code after claimed enhancements.

2026-12-25T11:45:00Z (Run 1487)
Added tools/narration_one_stop_guide.py and contract. One-stop soft guide combining existing state, recording/spot-check checklist with guiding questions for readiness/quality/placement, and next commands. Reduces sequential runs on the narration / Selected VO stage that feeds assembly. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step. Always verify actual code after claimed enhancements.

2026-12-25T09:30:00Z (Run 1486)
Added tools/caption_one_stop_guide.py and contract. One-stop soft guide combining existing cues, spot-check checklist with guiding questions for accuracy/timing/readability/flags, and next commands. Reduces sequential runs on the captions stage that feeds the publish path. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step. Always verify actual code after claimed enhancements.

2026-12-24T19:30:00Z (Run 1485)
Added tools/post_publish_one_stop_guide.py and contract. One-stop soft guide combining existing state, readiness checklist with guiding questions for observation/baseline/decision, and next commands. Reduces sequential runs on the post-publish stage that feeds experiment and optimization. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step. Always verify actual code after claimed enhancements.

2026-12-24T16:30:00Z (Run 1484)
Added tools/idea_one_stop_guide.py and contract. One-stop soft guide combining existing fields, starter skeleton with guiding questions, and channel alignment hints. Reduces sequential runs on the idea stage that feeds research and script. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step. Always verify actual code after claimed enhancements.

2026-12-24T15:22:00Z (Run 1483)
Added tools/research_one_stop_guide.py and contract. One-stop soft guide combining context, claim grouping, unfilled detection, starter structure with source questions and concrete notes. Reduces sequential runs on the research stage that feeds script. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step. Always verify actual code after claimed enhancements.

2026-12-24T10:15:00Z (Run 1482)
Added tools/script_one_stop_guide.py and contract. One-stop soft guide combining context, claim-grouped skeleton with word targets, expansion questions, and concrete placeholders. Reduces sequential runs on the highest-labor script stage. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step. Always verify actual code after claimed enhancements.

2026-12-24T08:21:00Z (Run 1481)
Added tools/next_best_action.py and contract. Packet-aware tool that surfaces only the single highest-remaining-minutes stage command (or OAuth if clear). Reduces "what next" decision labor across stages. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step. Always verify actual code after claimed enhancements.

Older next actions live in `docs/next_archive.md`.

Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish.
