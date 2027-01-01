# STATE

2027-01-01T23:17:50Z (Run 1525)

Added tools/metadata_review_assistant.py + contract: soft aggregated review signals for the Metadata stage (title/description/tags presence, lengths, placeholder status, tag count, basic channel-alignment flags). Surfaces a prioritized list of review items so a human can focus the wording/alignment spot-check instead of running multiple separate tools. Soft only; no invented metadata, no writes, no generation. Reduces sequential inspection + decision labor on metadata review (compounding for every future packet). Complements metadata_one_stop_guide.py, metadata_priority_actions.py, and metadata_full_check.py. STALL_OAUTH_IDLE continues (~56 days).

2027-01-01T21:16:00Z (Run 1524)

Added tools/qa_review_assistant.py + contract: soft aggregated review signals for the QA stage (media_qa.txt/qa_report.md presence and status PASS/FAIL/unknown, selected take presence/size/duration, card PNG count, export/master presence/size/ftyp). Surfaces a prioritized list of review items so a human can focus the technical/sensory spot-check instead of running multiple separate tools. Soft only; no invented media or PASS results, no writes, no encode. Reduces sequential inspection + decision labor on QA review (compounding for every future packet). Complements qa_one_stop_guide.py, qa_priority_actions.py, and media_qa.py. STALL_OAUTH_IDLE continues (~56 days).

2027-01-01T18:17:00Z (Run 1523)

Added tools/caption_review_assistant.py + contract: soft aggregated review signals for the captions stage (SRT presence, cue count/duration/avg CPS, major flag counts for fast/long/near-max/gaps, rough coverage vs take duration). Surfaces a prioritized list of review items so a human can focus the accuracy/readability spot-check instead of running multiple separate tools. Soft only; no invented cues or timings, no writes, no generation. Reduces sequential inspection + decision labor on captions review (compounding for every future packet). Complements caption_full_check.py, caption_priority_actions.py, and caption_spotcheck_assistant.py. STALL_OAUTH_IDLE continues (~56 days).

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
