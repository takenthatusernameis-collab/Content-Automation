# STATE

2026-12-21T15:45:00Z (Run 1469)

After Run 1468. Added tools/script_draft_progress_checker.py: a soft tool that reads draft.md (parses ## sections and WORDS: content), idea.md, and research.md/sources.md, counts words per mapped section, compares to soft targets, lists unused claims (soft substring), and for short sections prints mechanism-grounded notes + guiding questions. Added tools/script_draft_progress_checker_contract.py. Reduces mid-draft "how much more and which claims still unused" checking and decision labor on the highest recurring stage (script draft 6–18 min) by delivering a single progress report with next actions. Soft only; no invented content or writes. Complements script_section_expansion_guide.py and script_guided_draft_skeleton.py. Verified by local contract (fail-closed + help) and sample packet run on Q1. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-21T14:30:00Z (Run 1468)

After Run 1467. Added tools/script_section_expansion_guide.py: a soft tool that reads idea.md (topic/problem/mechanism) and research.md/sources.md (sample claims), groups claims by the same soft section assignment as prior tools, then for each major section prints the word-range target, assigned grounding claims, mechanism-grounded non-invented expansion note, and 2-3 specific guiding questions/angles that stay within sourced detail. Added tools/script_section_expansion_guide_contract.py. Reduces "what to expand and how far" decision labor on the highest recurring stage (script draft 6–18 min) by delivering focused claim-grounded guidance per section in one command. Soft only; no invented content or writes. Complements script_guided_draft_skeleton.py, script_claim_expander.py, and draft_expansion_coach.py. Verified by local contract (fail-closed + help) and sample packet run. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
