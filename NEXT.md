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

For agents: Prefer small reusable unblocked improvements that reduce human minutes in docs/labor_reduction_map.md or improve reliability. Always verify actual file contents after claimed edits (not just docs or commit messages). Minimize pure inspection runs and status-tool banner polish while STALL_OAUTH_IDLE persists. Recent: added metadata_full_check.py for combined extraction, length/completeness, channel-alignment flags, and next actions on the metadata stage that feeds publish. Individual stage plans cover idea, script, narration, cards, timeline, metadata, experiment, thumbnail, caption, assembly, research, post-publish, qa. Always verify code after claimed enhancements. Primary remains the human OAuth step.

See docs/HUMAN_PRIORITY.md and tools/human_next_action.py.


2026-12-22T15:30:00Z (Run 1473)
Added tools/metadata_full_check.py and contract. Soft combined tool that extracts title/description/tags, checks presence/length/placeholders/tag count, soft-matches channel patterns, and recommends next tools. Reduces metadata inspection labor that feeds the publish path. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step. Always verify actual code after claimed enhancements.

2026-12-22T10:15:00Z (Run 1472)
Added tools/idea_full_check.py and contract. Soft combined tool that extracts fields, checks completeness/length, soft-matches channel patterns, and recommends next tools. Reduces idea inspection labor that feeds research and script. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step. Always verify actual code after claimed enhancements.

2026-12-22T06:20:00Z (Run 1471)
Added tools/research_full_check.py and contract. Soft combined tool that extracts claims, detects unfilled sources, soft-matches unused claims vs draft/script WORDS, and recommends next tools. Reduces research inspection and claim-to-draft transfer labor that feeds the highest recurring script stage. Soft only. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Primary remains the human OAuth step. Always verify actual code after claimed enhancements.

Older next actions live in `docs/next_archive.md`.

Prefer truly new unblocked capabilities that reduce minutes in the labor map over pure inspection or further status-tool polish.
