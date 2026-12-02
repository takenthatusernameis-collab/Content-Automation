# PROGRESS

Older progress notes live in `docs/progress_archive.md`. Do not paste the archive back.

Updated: 2026-12-02T21:35:00Z (Run 1380)

## Latest measurable delta
- Enhanced priority_review_summary.py with prominent SYSTEM NEXT ACTION banner (OAuth stall + 10–20 min estimate + start commands), matching status_one_pager, status_report, review_dashboard, and prioritized_spotcheck. Reduces rediscovery of critical path during high-signal priority reviews. Verified by content push. No invented content.
- Videos published: 0. STALL_OAUTH_IDLE continues (~51 days). No provider write. Pre-upload path unchanged.
- Automated steps: many local gates + research/script/caption/metadata/idea/studio/experiment/quality/completeness/assets/vo/assembly/media_qa/timeline/script_expand helpers + prioritized spotcheck (with critical-path banner) + review dashboard (with critical-path banner) + status report (with critical-path banner) + status one-pager (with critical-path banner) + priority review summary (now with critical-path banner) + human review priority estimator + shared labor_estimates module (media-aware) + priority aggregator (with next step) + labor estimate with next step + tracking integrity check (CI-enforced) + run-number consistency check (CI-enforced) + human guidance integrity check (CI-enforced) + post-publish integrity check (CI-enforced) + production path integrity check (CI-enforced) + caption spot-check assistant + thumbnail spot-check assistant + script spot-check assistant + metadata spot-check assistant + idea spot-check assistant + research spot-check assistant + quality spot-check assistant + studio pin / end-screen spot-check assistant + experiment spot-check assistant + packet completeness assistant + assets spot-check assistant + vo spot-check assistant + assembly spot-check assistant + media_qa spot-check assistant + timeline spot-check assistant + script_expand spot-check assistant + spotcheck suite aggregator. Remaining recurring human: OAuth secrets + dispatch (one-time), then post-publish review.

## Compounding notes
- Pre-upload path (idea -> master after materialize) is reliable. Primary blocker remains human OAuth setup.
- Prefer tools that reduce minutes in the labor map or improve reliability over pure inspection or status restatement.
- Recurring failure pattern: claiming code/docs updates without verifying actual file contents (placeholders or stubs). Always check wc/head/grep after writes. This run verified by content push and SHA. Spotcheck suite, individual assistants, human review priority estimator, review dashboard, prioritized spotcheck, status report, status one-pager, priority review summary, and shared labor_estimates available.
- After first private video id: follow post_publish path (docs/q1_post_publish_prep.md, after_upload_steps.py).
- Tracking integrity, run-number consistency, human guidance integrity, post-publish integrity, and production path integrity are enforced on every selftest run.

See docs/labor_reduction_map.md for stage-by-stage minutes. Older history in docs/progress_archive.md.
