# STATE

2026-12-17T15:30:00Z (Run 1452)

After Run 1451. Added tools/portfolio_labor_summary.py + tools/portfolio_labor_summary_contract.py as a new unblocked capability for portfolio-level remaining labor overview across packet directories in videos/ (lightweight presence flags + estimated minutes aggregation). Soft only; no invented content. Surfaces highest-effort packets first, reducing future sequential inspection once multiple videos exist. STALL_OAUTH_IDLE continues (~53 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

2026-12-17T10:15:00Z (Run 1451)

After Run 1450. Added tools/qa_labor_action_plan.py + tools/qa_labor_action_plan_contract.py as a new unblocked capability for the media QA / readiness stage (est. 2-5 min). It invokes media_qa.py, extracts FAIL checks, and surfaces prioritized soft actions + recommended next commands for VO, cards, export. Soft only; no invented media. Updated docs/labor_reduction_map.md with the new stage. Updated unified_labor_action_plan.py STAGE_MINUTES to include qa (~3.5 min) so the aggregator weights it. STALL_OAUTH_IDLE continues (~53 days, HIGH / INCREASINGLY_SUSPICIOUS). No live packet or media commits.

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
