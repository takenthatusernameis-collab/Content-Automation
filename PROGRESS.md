# PROGRESS

Older progress notes live in `docs/progress_archive.md`. Do not paste the archive back.

Updated: 2026-12-05T04:20:00Z (Run 1392)

## Latest measurable delta
- Enhanced tools/script_focus_spotcheck.py with flag-specific recommended next commands (structure/bands, spoken-words comment, anti-slop, cadence, or proceed to pre-apply coach). Improves actionability of the highest-labor script stages checker and further reduces decision + invocation time. Soft estimates only. No invented content.
- Videos published: 0. STALL_OAUTH_IDLE continues (~51 days). No provider write. Pre-upload path unchanged.
- Automated steps: many local gates + research/script/caption/metadata/idea/studio/experiment/quality/completeness/assets/vo/assembly/media_qa/timeline/script_expand/format_structure/script_focus (now with next-step recs) helpers + prioritized spotcheck (with critical-path banner) + review dashboard (with critical-path banner) + status report (with critical-path banner) + status one-pager (with critical-path banner) + priority review summary (with critical-path banner) + human review priority estimator + shared labor_estimates module (now dynamic + media-aware) + priority aggregator (with next step) + labor estimate with next step + tracking integrity check (CI-enforced) + run-number consistency check (CI-enforced) + human guidance integrity check (CI-enforced) + post-publish integrity check (CI-enforced) + production path integrity check (CI-enforced) + caption spot-check assistant + thumbnail spot-check assistant + script spot-check assistant + metadata spot-check assistant + idea spot-check assistant + research spot-check assistant + quality spot-check assistant + studio pin / end-screen spot-check assistant + experiment spot-check assistant + packet completeness assistant + assets spot-check assistant + vo spot-check assistant + assembly spot-check assistant + media_qa spot-check assistant + timeline spot-check assistant + script_expand spot-check assistant + format_structure_spotcheck + script_focus_spotcheck + spotcheck suite aggregator (18) + stronger saturation_guard + enhanced stall_duration (calendar estimate) + current stall figures in primary human guidance + unblocked_priority.py + highest_labor_stage.py + recurring_labor_summary.py + top_labor_action_advisor.py (dynamic). Remaining recurring human: OAuth secrets + dispatch (one-time), then post-publish review.

## Compounding notes
- Pre-upload path (idea -> master after materialize) is reliable. Primary blocker remains human OAuth setup.
- Prefer tools that reduce minutes in the labor map or improve reliability over pure inspection or status restatement or banner polish.
- Recurring failure pattern: claiming code/docs updates without verifying actual file contents (placeholders or stubs). Always check wc/head/grep after writes. This run verified by commit. Spotcheck suite (18), individual assistants including script_focus (now with recommended next) and format_structure, human review priority estimator, review dashboard, prioritized spotcheck, status report, status one-pager, priority review summary, shared labor_estimates (dynamic), enhanced saturation_guard, stall_duration with calendar estimate, updated human guidance, unblocked_priority, highest_labor_stage, recurring_labor_summary, and top_labor_action_advisor (dynamic) available.
- After first private video id: follow post_publish path (docs/q1_post_publish_prep.md, after_upload_steps.py).
- Tracking integrity, run-number consistency, human guidance integrity, post-publish integrity, and production path integrity are enforced on every selftest run.

See docs/labor_reduction_map.md for stage-by-stage minutes. Older history in docs/progress_archive.md.
