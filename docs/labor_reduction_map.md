# Labor reduction map

Estimated remaining human minutes per stage for a typical packet (after Q1 pattern). Values are approximate and intended for prioritization only.

| Stage | Est. human min | Automation state | Notes |
|-------|----------------|------------------|-------|
| Research / idea lock | 2–8 | assisted | Queue + apply_idea; claim-source table helps + idea_spotcheck_assistant.py + research_spotcheck_assistant.py structured lists (reliability now locked by research_spotcheck_assistant_contract.py) | 
| Script draft + originality | 6–18 | assisted | apply_script dry-run + originality signals; anti-slop scanners + script_spotcheck_assistant.py + quality_spotcheck_assistant.py (reliability now locked by quality_spotcheck_assistant_contract.py) + format_structure_spotcheck.py + script_focus_spotcheck.py (now with recommended next) + draft_expansion_planner.py (precise midpoint deltas; uses shared word_bands.py; reliability now locked by draft_expansion_planner_contract.py) + draft_expansion_coach.py (progress table + SHORT-beat checklists; reliability now locked by draft_expansion_coach_contract.py) structured lists + script_full_review_coach.py (consolidated expansion+quality; reliability now locked by script_full_review_coach_contract.py) + script_stage_next.py (single recommended next; reliability now locked by script_stage_next_contract.py) | 
| Script final / expand | 4–12 | assisted | script_expander + quality_scan + script_spotcheck_assistant.py + quality_spotcheck_assistant.py + script_expand_spotcheck_assistant.py (reliability now locked by script_expand_spotcheck_assistant_contract.py) + format_structure_spotcheck.py + script_focus_spotcheck.py (now with recommended next) + draft_expansion_planner.py (precise midpoint deltas; uses shared word_bands.py; reliability now locked by draft_expansion_planner_contract.py) + draft_expansion_coach.py (progress table + SHORT-beat checklists; reliability now locked by draft_expansion_coach_contract.py) structured list + soft flags for section bands / missing comment / structure + script_full_review_coach.py (reliability now locked by script_full_review_coach_contract.py) + script_stage_next.py (reliability now locked by script_stage_next_contract.py) | 
| Metadata (title/desc/tags/chapters/comment) | 1–3 | assisted | metadata_bundle + publish_brief locks + metadata_spotcheck_assistant.py structured list (reliability now locked by metadata_spotcheck_assistant_contract.py) |
| Narration (Selected VO) | 0 (Q1 generated) / 15–40 (future human) | READY_FOR_MEDIA | Generated take authorized for Q1; human recording optional later + vo_spotcheck_assistant.py structured list (reliability now locked by vo_spotcheck_assistant_contract.py) + soft flags for missing session / placeholder / missing take |
| Cards / visuals | 0–5 | READY_FOR_MEDIA | Deterministic card_generator; gitignored + assets_spotcheck_assistant.py structured list + soft flags for missing/not-ready cards |
| Captions spot-check | 3–6 | assisted | caption_spotcheck_assistant.py structured list + soft flags (reliability now locked by caption_spotcheck_assistant_contract.py); hard gate caption_gate.py |
| Thumbnail review | 1–3 | assisted | thumbnail_spotcheck_assistant.py structured list + soft flags (size/dims/aspect; reliability now locked by thumbnail_spotcheck_assistant_contract.py); sensory still human |
| Timeline / assembly planning | 1–3 | PLAN_BUILT / READY_FOR_MEDIA | timeline.py dry-run + timeline_spotcheck_assistant.py structured list + soft flags for not_ready / vo_missing / cards_incomplete |
| Assembly / encode | 0 | PLAN_BUILT / READY_FOR_MEDIA | assemble --execute gated on media_qa PASS + assembly_spotcheck_assistant.py structured list + soft flags for HOLD / missing ffmpeg / not ready |
| Media QA | 0 | READY_FOR_MEDIA | media_qa + export_probe fail-closed + media_qa_spotcheck_assistant.py structured list + soft flags for FAIL / levels not_ok / gate_FAIL |
| Upload + captions + thumb | 0 once secrets set | READY_FOR_CREDENTIAL | youtube_upload dry-run ready; execute needs OAuth |
| Studio pin / end-screen | 1–3 | assisted | studio_pin_end_screen_spotcheck_assistant.py structured list + soft flags + Studio reminder; Data API cannot finish clicks |
| Feedback collect (after +10d) | 0 once secrets set | READY_FOR_CREDENTIAL | youtube_feedback dry-run ready |
| Experiment decide | 3–7 | assisted | experiment_loop + decision file; needs real metrics + experiment_spotcheck_assistant.py structured list (reliability now locked by experiment_spotcheck_assistant_contract.py) |
| Packet readiness / completeness | 0.5–1 | assisted | packet_completeness_assistant.py structured list + soft flags for missing key files |
| **OAuth secrets (one-time)** | **10–20** | **BLOCKED** | **Sole remaining publish gate; STALL_OAUTH_IDLE** |

**Total recurring human minutes per video after first publish:** target < 30 once secrets exist and Studio clicks are accepted.

**Current system human minutes to first private video:** ~10–20 (OAuth only).

Updated: 2026-12-12T12:00:00Z (Run 1427). Added tools/metadata_spotcheck_assistant_contract.py as a fail-closed reliability lock for the metadata spot-check assistant (structured title/desc/tags reports + soft flags for Metadata stage). Further reduces future verification labor for that surface. metadata_spotcheck_assistant.py reliability now locked. Prior: Added tools/research_spotcheck_assistant_contract.py as a fail-closed reliability lock for the research spot-check assistant (structured status / sources / facts + soft flags for Research / idea lock stage). Further reduces future verification labor for that surface. research_spotcheck_assistant.py reliability now locked. Prefer reductions that compound across many videos.
