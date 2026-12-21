# STATE

2026-12-21T06:18:00Z (Run 1466)

After Run 1465. Added tools/script_section_word_targets.py: a soft tool that prints suggested spoken-word ranges per section (Hook 20–35, Problem, Mechanism, Evidence/Example, Failure/edge, Payoff, Close) grounded in docs/format.md total target ~1200 (band 900–1500). Added tools/script_section_word_targets_contract.py. Reduces recurring “how much should this section be?” decision labor when expanding a draft skeleton on the highest recurring stage (script draft 6–18 min). Soft only; no invented content or writes. Complements script_draft_skeleton_from_claims.py, script_claim_expander.py, and words.py. Verified by local contract (help + no-packet run). STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-20T16:20:00Z (Run 1465)

After Run 1464. Added tools/script_draft_skeleton_from_claims.py: a soft tool that reads idea.md (topic/problem/mechanism) and research.md/sources.md (sample claims), groups claims by the same soft section assignment as script_claim_mapper.py / script_claim_expander.py, then prints a copy-pasteable draft.md skeleton with claims pre-placed as bullets under matching sections plus mechanism-grounded non-invented expansion notes and concrete-element placeholders. Added tools/script_draft_skeleton_from_claims_contract.py. Reduces claim-to-draft transfer and blank-page labor on the highest recurring stage (script draft 6–18 min) by delivering a ready structured starting point without inventing prose. Soft only; no invented content or writes. Complements script_claim_expander.py, script_claim_mapper.py, script_outline_from_sources.py, and concrete_gap_filler.py. Verified by local contract (fail-closed + help) and sample packet run. STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-20T12:21:00Z (Run 1464)

After Run 1463. Added tools/script_claim_expander.py: a soft tool that reads idea.md (topic/problem/mechanism) and research.md/sources.md (sample claims), groups claims by the same soft section assignment as script_claim_mapper.py, then prints per-section non-invented expansion notes grounded in the packet mechanism. Added tools/script_claim_expander_contract.py. Reduces claim-to-draft transfer and expansion labor on the highest recurring stage (script draft 6–18 min) by turning the claim map into ready section guidance without inventing prose. Soft only; no invented content or writes. Complements script_claim_mapper.py, script_outline_from_sources.py, and concrete_gap_filler.py. Verified by local contract (fail-closed + help). STALL_OAUTH_IDLE continues (~54 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
