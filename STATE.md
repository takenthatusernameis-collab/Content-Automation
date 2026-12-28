# STATE

2026-12-28T11:30:00Z (Run 1501)

Added tools/research_priority_actions.py + contract: soft ranked list of top research-stage actions from idea presence, research/sources presence, claim count, and unfilled sources. Reduces sequential check + decision labor on the research stage (4–8 min) that feeds the highest-labor script stage. Soft only; no invented sources or claims, no writes. Complements existing one-stop and gap filler. STALL_OAUTH_IDLE continues (~55 days).

2026-12-27T20:15:00Z (Run 1500)

Added tools/assembly_priority_actions.py + contract: soft ranked list of top assembly-stage actions from selected-take presence/size, cards signal, timeline/plan presence, and export/master status. Reduces sequential check + decision labor on the assembly stage (0–15 min). Soft only; no invented media, no writes, no ffmpeg execute. Complements existing one-stop and labor plan. STALL_OAUTH_IDLE continues (~54 days).

2026-12-27T17:25:00Z (Run 1499)

Added tools/narration_priority_actions.py + contract: soft ranked list of top narration-stage actions from script readiness, selected-take presence/size, and vo_session status. Reduces sequential check + decision labor on the highest-variance narration / Selected VO stage (0–30 min). Soft only; no invented audio, no writes, no TTS. Complements existing one-stop and labor plan. STALL_OAUTH_IDLE continues (~54 days).

2026-12-27T16:30:00Z (Run 1498)

Added tools/script_priority_actions.py + contract: soft ranked list of top script-stage actions from concrete flags and section length vs targets. Reduces sequential scan + decision labor on the highest recurring script stage (6–18 min). Soft only; no invented prose, no writes. Complements existing one-stop and scans. STALL_OAUTH_IDLE continues (~54 days).

Older state notes live in `docs/state_archive.md`. Do not paste the archive back.
