# Labor reduction map

Estimated remaining human minutes per stage for a typical packet (after Q1 pattern). Values are approximate and intended for prioritization only.

| Stage | Est. human min | Automation state | Notes |
|-------|----------------|------------------|-------|
| Research / idea lock | 2–8 | assisted | Queue + apply_idea; claim-source table helps + idea_spotcheck_assistant.py + research_spotcheck_assistant.py structured lists | 
| Script draft + originality | 6–18 | assisted | apply_script dry-run + originality signals; anti-slop scanners + script_spotcheck_assistant.py + quality_spotcheck_assistant.py + format_structure_spotcheck.py structured lists | 
| Script final / expand | 4–12 | assisted | script_expander + quality_scan + script_spotcheck_assistant.py + quality_spotcheck_assistant.py + script_expand_spotcheck_assistant.py + format_structure_spotcheck.py structured list + soft flags for section bands / missing comment / structure | 
| Metadata (title/desc/tags/chapters/comment) | 1–3 | assisted | metadata_bundle + publish_brief locks + metadata_spotcheck_assistant.py structured list |
| Narration (Selected VO) | 0 (Q1 generated) / 15–40 (future human) | READY_FOR_MEDIA | Generated take authorized for Q1; human recording optional later + vo_spotcheck_assistant.py structured list + soft flags for missing session / placeholder / missing take |
| Cards / visuals | 0–5 | READY_FOR_MEDIA | Deterministic card_generator; gitignored + assets_spotcheck_assistant.py structured list + soft flags for missing/not-ready cards |
| Captions spot-check | 3–6 | assisted | caption_spotcheck_assistant.py structured list + soft flags; hard gate caption_gate.py |
| Thumbnail review | 1–3 | assisted | thumbnail_spotcheck_assistant.py structured list + soft flags (size/dims/aspect); sensory still human |
| Timeline / assembly planning | 1–3 | PLAN_BUILT / READY_FOR_MEDIA | timeline.py dry-run + timeline_spotcheck_assistant.py structured list + soft flags for not_ready / vo_missing / cards_incomplete |
| Assembly / encode | 0 | PLAN_BUILT / READY_FOR_MEDIA | assemble --execute gated on media_qa PASS + assembly_spotcheck_assistant.py structured list + soft flags for HOLD / missing ffmpeg / not ready |
| Media QA | 0 | READY_FOR_MEDIA | media_qa + export_probe fail-closed + media_qa_spotcheck_assistant.py structured list + soft flags for FAIL / levels not_ok / gate_FAIL |
| Upload + captions + thumb | 0 once secrets set | READY_FOR_CREDENTIAL | youtube_upload dry-run ready; execute needs OAuth |
| Studio pin / end-screen | 1–3 | assisted | studio_pin_end_screen_spotcheck_assistant.py structured list + soft flags + Studio reminder; Data API cannot finish clicks |
| Feedback collect (after +10d) | 0 once secrets set | READY_FOR_CREDENTIAL | youtube_feedback dry-run ready |
| Experiment decide | 3–7 | assisted | experiment_loop + decision file; needs real metrics + experiment_spotcheck_assistant.py structured list |
| Packet readiness / completeness | 0.5–1 | assisted | packet_completeness_assistant.py structured list + soft flags for missing key files |
| **OAuth secrets (one-time)** | **10–20** | **BLOCKED** | **Sole remaining publish gate; STALL_OAUTH_IDLE** |

**Total recurring human minutes per video after first publish:** target < 30 once secrets exist and Studio clicks are accepted.

**Current system human minutes to first private video:** ~10–20 (OAuth only).

Updated: 2026-12-05T01:35:00Z (Run 1390). Shared labor_estimates.py is the single source of truth for stage midpoints + presence bonuses (now media-aware: higher reduction when Selected VO / card PNGs / captions.srt exist on disk) used by prioritized_spotcheck.py, review_dashboard.py, and human_review_priority.py. Priority review summary, status one-pager, status report, prioritized spotcheck, and review dashboard now all include a prominent SYSTEM NEXT ACTION banner for the OAuth stall, reducing rediscovery during high-signal priority reviews, concise status checks, detailed status checks, packet reviews, and prioritized reviews. Prioritized spotcheck (tools/prioritized_spotcheck.py) reduces review scan + tool-invocation overhead by running only high-remaining-minutes stages (above threshold, capped). Review dashboard (tools/review_dashboard.py) reduces review-planning / decision + tool-invocation overhead by surfacing a prioritized remaining-minutes list with suggested spotcheck commands. Human review priority estimator (tools/human_review_priority.py) reduces review-planning / decision overhead by surfacing a prioritized remaining-minutes list. Script expand spot-check assistant reduces script final / expand review minutes. Format structure spotcheck reduces structure presence review minutes for draft/expand. Timeline spot-check assistant reduces timeline / assembly planning review minutes. Media QA spot-check assistant reduces media QA review minutes. Assembly spot-check assistant reduces assembly readiness verification minutes. VO spot-check assistant reduces narration / Selected VO review minutes. Assets spot-check assistant reduces cards/visuals review minutes. Packet completeness assistant reduces readiness verification minutes. Quality spot-check assistant reduces script draft/originality review minutes. Research spot-check assistant reduces verification minutes. Experiment spot-check assistant reduces decide review minutes. Spotcheck suite (now 17 stages) reduces multi-stage review invocation overhead. Studio pin / end-screen spot-check reduced via assistant. Idea spot-check reduced via assistant. Metadata spot-check reduced via assistant. Script spot-check reduced via assistant. Thumbnail spot-check reduced via assistant. Caption spot-check reduced via assistant. Prefer reductions that compound across many videos.
