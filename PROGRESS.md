# PROGRESS

Updated: 2026-11-30T19:25:00Z (Run 1370)

## Latest measurable delta
- Added tools/human_review_priority.py. Estimates remaining human review minutes per stage for a packet (labor map midpoints + file-presence bonuses) and prints a prioritized list. Reduces estimated human review-planning / decision overhead minutes (labor map). Verified by local test and re-fetch. No invented content.
- Videos published: 0. STALL_OAUTH_IDLE continues (~51 days). No provider write. Pre-upload path unchanged.
- Automated steps: many local gates + research/script/caption/metadata/idea/studio/experiment/quality/completeness/assets/vo/assembly/media_qa/timeline/script_expand helpers + human review priority estimator + priority aggregator (with next step) + labor estimate with next step + tracking integrity check (CI-enforced) + run-number consistency check (CI-enforced) + status one-pager + human guidance integrity check (CI-enforced) + post-publish integrity check (CI-enforced) + production path integrity check (CI-enforced) + caption spot-check assistant + thumbnail spot-check assistant + script spot-check assistant + metadata spot-check assistant + idea spot-check assistant + research spot-check assistant + quality spot-check assistant + studio pin / end-screen spot-check assistant + experiment spot-check assistant + packet completeness assistant + assets spot-check assistant + vo spot-check assistant + assembly spot-check assistant + media_qa spot-check assistant + timeline spot-check assistant + script_expand spot-check assistant + spotcheck suite aggregator. Remaining recurring human: OAuth secrets + dispatch (one-time), then post-publish review.

## Compounding notes
- Pre-upload path (idea -> master after materialize) is reliable. Primary blocker remains human OAuth setup.
- Prefer tools that reduce minutes in the labor map or improve reliability over pure inspection or status restatement.
- Recurring failure pattern: claiming code/docs updates without verifying actual file contents (placeholders or stubs). Always check wc/head/grep after writes. This run verified by re-fetch after push. Spotcheck suite, individual assistants, and human review priority estimator available.
- After first private video id: follow post_publish path (docs/q1_post_publish_prep.md, after_upload_steps.py).
- Tracking integrity, run-number consistency, human guidance integrity, post-publish integrity, and production path integrity are enforced on every selftest run.

See docs/labor_reduction_map.md for stage-by-stage minutes. Older history in docs/progress_archive.md.
