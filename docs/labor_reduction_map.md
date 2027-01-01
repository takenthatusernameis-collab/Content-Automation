# Labor Reduction Map

Updated: 2027-01-01T23:17:50Z (Run 1525)

Soft estimates of remaining recurring human minutes per packet after current automation.
One-time OAuth gate is excluded from prioritization. Midpoints drive tools/highest_labor_stage.py, tools/labor_estimates.py, tools/packet_labor_estimate.py, tools/post_publish_labor_estimate.py, tools/high_labor_priority_actions.py, tools/high_labor_full_check.py, and tools/high_labor_minutes_next.py.
One-stop guides now exist for every major stage and further reduce sequential decision labor. Priority action aggregators exist for all major stages plus a cross-stage packet aggregator. Per-packet remaining-minutes estimator ranks incomplete stages. Post-publish estimator ranks incomplete post stages. High-labor focus ranks the top four recurring stages. High-labor full check collapses status of the top four into one view. High-labor minutes next surfaces remaining minutes + single next. Script review assistant aggregates focused review signals for the highest text stage. Narration review assistant aggregates focused listen/spot-check signals for the highest-variance stage. Research review assistant aggregates focused source-fill/grounding signals for the research stage. Assembly review assistant aggregates focused master spot-check signals for the assembly stage. Caption review assistant aggregates focused accuracy/readability review signals for the captions stage. QA review assistant aggregates focused technical/sensory review signals for the QA stage. Metadata review assistant aggregates focused wording/alignment review signals for the metadata stage.

| Stage              | Est. human min | Automation state                  | Notes |
|--------------------|----------------|-----------------------------------|-------|
| OAuth / upload     | 10–20 (one-time) | BLOCKED (STALL_OAUTH_IDLE)     | Three GitHub Actions secrets + one execute=true dispatch. Sole remaining human gate. Do not poll. |
| Narration          | 0–30           | assisted (one-stop + priority actions + adapter + review assistant)    | Generated fallback authorized for Q1; human spot-check of take. narration_one_stop_guide.py + narration_priority_actions.py + narration_review_assistant.py (Run 1520) reduce start and review labor. |
| Script             | 6–18           | assisted (one-stop + priority actions + writers + review assistant)    | script_one_stop_guide.py + script_priority_actions.py + expansion tools + script_review_assistant.py (Run 1519). Still highest recurring text labor; review assistant reduces multi-tool sequential inspection. |
| Assembly           | 0–15           | assisted (one-stop + priority actions + planner + review assistant)    | timeline_one_stop_guide.py + assembly_priority_actions.py + assemble.py + assembly_review_assistant.py (Run 1522). Human verification of cut list / export; review assistant reduces sequential inspection. |
| Research           | 4–8            | assisted (one-stop + priority actions + review assistant)              | research_one_stop_guide.py + research_priority_actions.py + research_review_assistant.py (Run 1521). Claim grounding remains human; review assistant reduces sequential inspection. |
| Post-publish       | 3–8            | assisted (one-stop + priority actions + labor estimate) | post_publish_one_stop_guide.py + post_publish_priority_actions.py + post_publish_labor_estimate.py (Run 1515). Requires real video id + observation window. |
| Experiment decide  | 3–7            | assisted (one-stop + priority actions)              | experiment_one_stop_guide.py + experiment_priority_actions.py. No invented baselines. |
| Caption            | 3–6            | assisted (one-stop + priority actions + review assistant)              | caption_one_stop_guide.py + caption_priority_actions.py + caption_review_assistant.py (Run 1523). Draft aligner exists; human spot-check; review assistant reduces sequential inspection. |
| QA                 | 2–5            | assisted (one-stop + priority actions + review assistant)              | qa_one_stop_guide.py + qa_priority_actions.py + qa_review_assistant.py (Run 1524). Full checks available; review assistant reduces sequential inspection. |
| Idea               | 2–5            | assisted (one-stop + priority actions)              | idea_one_stop_guide.py + idea_priority_actions.py. |
| Cards              | 0–5            | assisted (one-stop + priority actions)              | cards_one_stop_guide.py + cards_priority_actions.py. Deterministic generator exists. |
| Timeline           | 1–3            | assisted (one-stop + priority actions)              | timeline_one_stop_guide.py + timeline_priority_actions.py (Run 1512). Reduces sequential planning. |
| Metadata           | 1–3            | assisted (one-stop + priority actions + review assistant)              | metadata_one_stop_guide.py + metadata_priority_actions.py + metadata_review_assistant.py (Run 1525). Review assistant reduces sequential inspection. |
| Thumbnail          | 1–3            | assisted (one-stop + priority actions)              | thumbnail_one_stop_guide.py + thumbnail_priority_actions.py. |
| Chapters           | 1–4            | assisted (one-stop + priority actions)              | chapters_one_stop_guide.py + chapters_priority_actions.py. |
| End-screen         | 1–3            | assisted (one-stop + priority actions)              | end_screen_one_stop_guide.py + end_screen_priority_actions.py. |
| Cross-stage packet | 1–2            | assisted (packet_priority_actions + packet_labor_estimate + high_labor_priority_actions + high_labor_full_check + high_labor_minutes_next) | packet_priority_actions.py (Run 1513) reduces stage-selection. packet_labor_estimate.py (Run 1514) ranks remaining minutes. high_labor_priority_actions.py (Run 1516) focuses the top four recurring stages. high_labor_full_check.py (Run 1517) collapses their status into one view. high_labor_minutes_next.py (Run 1518) surfaces remaining minutes + single next. |

## Prioritization guidance
- Highest recurring (excluding one-time OAuth): Narration / Script / Assembly.
- Prefer tools or prompts that cut minutes in those stages over further status polish.
- All major stages now have a *_one_stop_guide.py that collapses sequential start commands into one package. Priority aggregators exist for all major stages. Cross-stage packet aggregator, per-packet labor estimator, post-publish labor estimator, high-labor focus, high-labor full check, high-labor minutes next, script review assistant, narration review assistant, research review assistant, assembly review assistant, caption review assistant, QA review assistant, and metadata review assistant further reduce selection, prioritization, and inspection labor.
- Primary remaining action for the system is the human OAuth step (see docs/HUMAN_PRIORITY.md).

Do not invent minutes or media. Estimates are soft midpoints for agent prioritization only.
