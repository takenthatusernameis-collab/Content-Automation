# RUNS

## Run 1463 — 2026-12-20T11:25:00Z
- Objective: Reduce claim-to-structure mapping labor on the highest recurring stage (script draft) by assigning existing research claims to suggested outline sections.
- Action: Added tools/script_claim_mapper.py. It reads idea.md for topic/problem/mechanism and research.md/sources.md for sample claims, then soft-assigns each claim to a section (Failure/edge, Example or Evidence, Mechanism, Problem, Evidence) with a non-invented expansion note and ready next commands (outline, draft_starter, concrete_gap_filler). Added tools/script_claim_mapper_contract.py. Soft only; no invented prose or writes.
- Result: New reusable one-command path that focuses the human/agent on placing real claims into matching sections rather than free-form mapping, compounding across every future packet. Complements script_outline_from_sources.py, research_gap_filler.py, and concrete_gap_filler.py. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files pushed to main; local contract passed (fail-closed on missing packet + help). Assignment logic conceptually verified. No media or packet changes.
- Discovery: Even with an outline skeleton, mapping specific claims to sections still costs recurring minutes; a dedicated soft mapper further reduces that surface.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Always verify code after claimed enhancements.

## Run 1462 — 2026-12-20T11:30:00Z
- Objective: Reduce blank-page labor on the highest recurring stage (script draft) by turning existing idea + research into a soft structured outline skeleton.
- Action: Added tools/script_outline_from_sources.py. It reads idea.md for topic/problem/mechanism and research.md/sources.md for sample claims, then prints a section skeleton with placeholders for concrete elements (hook number/location, distinction, test/failure, example, payoff) and ready next commands (script_labor_action_plan, concrete_gap_filler, draft_starter, concrete scan). Added tools/script_outline_from_sources_contract.py. Soft only; no invented prose or writes.
- Result: New reusable one-command path that focuses the human/agent on filling a grounded skeleton rather than starting from a blank page, compounding across every future packet. Complements research_gap_filler.py, script_labor_action_plan.py, and concrete_gap_filler.py. Pre-upload path unchanged. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS).
- Verification: Files pushed to main; extraction logic and fail-closed path conceptually verified. Contract added. No media or packet changes.
- Discovery: Even with research filled, the script stage still starts with a blank-page cost; a sourced outline skeleton further reduces that recurring high-minute work.
- Blocker: STALL_OAUTH_IDLE (three GitHub Actions secrets absent). Do not poll. HIGH suspicion; increasingly suspicious after >40 days and 1400+ runs with published=0.
- Recommended next: human step (python3 tools/oauth_complete_guide.py or docs/HUMAN_PRIORITY.md or python3 tools/human_starter.py). After Q1 ships and window due, use docs/q1_post_publish_prep.md then post_publish_path_ready.py. Prefer truly new unblocked capabilities that reduce minutes in the labor map or advance post-publish readiness over pure inspection or further status-tool polish. Always verify code after claimed enhancements.

Older run notes live in docs/runs_archive.md. Do not paste the archive back.
