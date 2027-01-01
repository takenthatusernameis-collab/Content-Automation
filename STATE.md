# STATE

2027-01-01T21:16:00Z (Run 1524)

Added tools/qa_review_assistant.py + contract: soft aggregated review signals for the QA stage (media_qa.txt/qa_report.md presence and status PASS/FAIL/unknown, selected take presence/size/duration, card PNG count, export/master presence/size/ftyp). Surfaces a prioritized list of review items so a human can focus the technical/sensory spot-check instead of running multiple separate tools. Soft only; no invented media or PASS results, no writes, no encode. Reduces sequential inspection + decision labor on QA review (compounding for every future packet). Complements qa_one_stop_guide.py, qa_priority_actions.py, and media_qa.py. STALL_OAUTH_IDLE continues (~56 days).

2027-01-01T18:17:00Z (Run 1523)

Added tools/caption_review_assistant.py + contract: soft aggregated review signals for the captions stage (SRT presence, cue count/duration/avg CPS, major flag counts for fast/long/near-max/gaps, rough coverage vs take duration). Surfaces a prioritized list of review items so a human can focus the accuracy/readability spot-check instead of running multiple separate tools. Soft only; no invented cues or timings, no writes, no generation. Reduces sequential inspection + decision labor on captions review (compounding for every future packet). Complements caption_full_check.py, caption_priority_actions.py, and caption_spotcheck_assistant.py. STALL_OAUTH_IDLE continues (~56 days).

2027-01-01T15:32:00Z (Run 1522)

Added tools/assembly_review_assistant.py + contract: soft aggregated review signals for the high-labor assembly stage (selected take presence/size, cards planned vs present, timeline/plan presence, export/master presence/size/ftyp header). Surfaces a prioritized list of review items so a human can focus the master spot-check instead of running multiple separate tools. Soft only; no invented media, no writes, no ffmpeg execute. Reduces sequential inspection + decision labor on assembly review (compounding for every future packet). Complements assembly_full_check.py, assembly_priority_actions.py, and assembly_spotcheck_assistant.py. STALL_OAUTH_IDLE continues (~56 days).

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
