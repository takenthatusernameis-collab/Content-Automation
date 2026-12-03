# HUMAN PRIORITY — sole remaining step

**Videos published: 0. Pre-upload path complete. Media ready after materialize.**

**STALL_OAUTH_IDLE: 1300+ runs, ~50+ days, HIGH / INCREASINGLY_SUSPICIOUS. This is the only blocker. Agent pure-confirmation runs have diminishing returns; the suite is green and the path is locked.**

For exact calendar-day estimate and suspicion_level: `python3 tools/stall_duration.py`

## Exact next action (10-20 minutes)

1. Run once:
   ```bash
   python3 tools/human_starter.py
   ```
   It checks environment, prints the HIGH stall status, and shows the one-pager.

   Or for a single self-contained page with deep links, copy-paste commands, recovery notes, and success criteria:
   ```bash
   python3 tools/oauth_complete_guide.py
   ```

2. Follow the printed sequence exactly:
   - Mint refresh token with preferred scopes: `https://www.googleapis.com/auth/youtube.force-ssl` + `https://www.googleapis.com/auth/yt-analytics.readonly`
     (force-ssl already covers youtube.upload and broader management; requesting overlapping scopes like youtube + youtube.upload + force-ssl can cause consent rejection. youtube.upload alone is insufficient for captions.)
   - Optional soft format check (after export; never prints values):
     ```bash
     python3 tools/oauth_credential_format_check.py
     ```
   - `gh secret set` the three values (paste into prompts; never on command line)
   - One dispatch:
     ```bash
     gh workflow dispatch youtube-production.yml --repo takenthatusernameis-collab/Content-Automation -f execute=true -f collect_feedback=false
     ```

3. Confirm success by a private video id appearing in the Actions log and packet upload_state.json. Do not invent an id. Do not re-dispatch until the id is visible.

   After the id appears, verify the trusted locks with:
   ```bash
   python3 tools/contracts_suite.py && python3 tools/human_success_check.py
   ```
   Then: `python3 tools/post_publish_sequence.py`

Full details: `docs/human_oauth_checklist.md`

Do not poll secrets from agents. Do not scaffold Q2. Do not rematerialize media if present.

This file exists so a human opening the repo sees the single action immediately. Agents: do not rewrite this solely to refresh the date.

## Required GitHub Actions secret names

The owner must add these repository secrets manually. This document contains the names only; never commit, print, retrieve, or copy their values into source files or logs.

- `YOUTUBE_CLIENT_ID`
- `YOUTUBE_CLIENT_SECRET`
- `YOUTUBE_REFRESH_TOKEN`

Once the three values have been entered by the owner, follow the existing human starter / OAuth completion guide and perform the single explicitly approved `execute=true` dispatch. Do not poll secret values or attempt to synthesize credentials. The production workflow remains blocked until that human step is completed.
