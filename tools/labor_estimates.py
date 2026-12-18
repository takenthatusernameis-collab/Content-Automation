#!/usr/bin/env python3
"""Shared soft labor minute estimates derived from docs/labor_reduction_map.md.

Provides:
- get_action_plan_stage_minutes(): dict of stage key -> midpoint minutes
- estimate_remaining(packet): prioritized list of (key, remaining_mins, label, recommended_tool)
- recommended_command(key, tool, packet): copy-paste next command for a stage

Soft only. Does not invent content or bypass hard gates.
Midpoints are fixed from the current labor map so estimates stay consistent.
"""

from __future__ import annotations

from pathlib import Path

# Midpoints from docs/labor_reduction_map.md (Run 1453 era). Soft prioritization only.
_STAGE_MINUTES = {
    "idea": 3.5,          # 2–5
    "script": 10.0,       # 6–18 / 4–12 average-ish
    "research": 6.0,      # 4–8
    "post_publish": 5.5,  # 3–8
    "qa": 3.5,            # 2–5
    "caption": 4.5,       # 3–6
    "experiment": 5.0,    # 3–7
    "thumbnail": 2.0,     # 1–3
    "metadata": 2.0,      # 1–3
    "timeline": 2.0,      # 1–3
    "cards": 2.5,         # 0–5
    "narration": 15.0,    # 0–30
    "assembly": 7.5,      # 0–15
}


def get_action_plan_stage_minutes() -> dict[str, float]:
    """Return the shared midpoint minutes used by action-plan aggregators."""
    return dict(_STAGE_MINUTES)


def _has_file(packet: Path, *names: str) -> bool:
    return any((packet / n).is_file() for n in names)


def _has_dir(packet: Path, name: str) -> bool:
    return (packet / name).is_dir()


def estimate_remaining(packet: Path) -> list[tuple[str, float, str, str]]:
    """Return stages with remaining soft minutes, highest first.

    Each item: (key, remaining_minutes, human_label, recommended_tool_basename)
    Remaining is the full midpoint if the primary artifact is missing, else 0.
    """
    stages: list[tuple[str, float, str, str]] = []

    # Idea
    if not _has_file(packet, "idea.md"):
        stages.append(("idea", _STAGE_MINUTES["idea"], "Idea / topic selection", "idea_labor_action_plan.py"))

    # Research
    if not _has_file(packet, "research.md", "sources.md"):
        stages.append(("research", _STAGE_MINUTES["research"], "Research / claim sourcing", "research_labor_action_plan.py"))

    # Script
    if not _has_file(packet, "script.md", "draft.md"):
        stages.append(("script", _STAGE_MINUTES["script"], "Script draft + originality / final", "script_labor_action_plan.py"))

    # Narration / VO
    has_vo = _has_dir(packet, "vo") or any(packet.glob("vo/*selected*"))
    if not has_vo and not _has_file(packet, "vo_session.md"):
        stages.append(("narration", _STAGE_MINUTES["narration"], "Narration / Selected VO", "narration_labor_action_plan.py"))

    # Cards
    if not _has_dir(packet, "cards"):
        stages.append(("cards", _STAGE_MINUTES["cards"], "Cards / visuals", "cards_labor_action_plan.py"))

    # Timeline / assembly planning
    if not _has_file(packet, "timeline.json", "assembly_plan.md"):
        stages.append(("timeline", _STAGE_MINUTES["timeline"], "Timeline / assembly planning", "timeline_labor_action_plan.py"))

    # Assembly / export
    if not _has_file(packet, "export/master.mp4"):
        stages.append(("assembly", _STAGE_MINUTES["assembly"], "Master assembly / export", "assembly_labor_action_plan.py"))

    # QA
    if not _has_file(packet, "media_qa.txt", "qa_report.md"):
        stages.append(("qa", _STAGE_MINUTES["qa"], "Media QA / readiness", "qa_labor_action_plan.py"))

    # Captions
    if not _has_file(packet, "captions.srt", "captions.md"):
        stages.append(("caption", _STAGE_MINUTES["caption"], "Captions spot-check", "caption_labor_action_plan.py"))

    # Thumbnail
    if not _has_file(packet, "thumbnail.png", "thumbnail.md"):
        stages.append(("thumbnail", _STAGE_MINUTES["thumbnail"], "Thumbnail review", "thumbnail_labor_action_plan.py"))

    # Metadata / publish
    if not _has_file(packet, "publish.md"):
        stages.append(("metadata", _STAGE_MINUTES["metadata"], "Metadata", "metadata_labor_action_plan.py"))

    # Experiment prep
    if not _has_file(packet, "experiment_baseline.json", "experiment_notes.md"):
        stages.append(("experiment", _STAGE_MINUTES["experiment"], "Experiment decide", "experiment_labor_action_plan.py"))

    # Post-publish (only meaningful after video id; soft flag if missing state)
    if not _has_file(packet, "upload_state.json", "feedback_state.json"):
        stages.append(("post_publish", _STAGE_MINUTES["post_publish"], "Post-publish / feedback", "post_publish_labor_action_plan.py"))

    # Sort highest remaining first
    stages.sort(key=lambda x: -x[1])
    return stages


def recommended_command(key: str, tool: str, packet: Path) -> str:
    """Return a copy-paste recommended next command for the stage."""
    p = str(packet)
    # Special-case the highest-labor script stages
    if key == "script":
        return f"python3 tools/script_stage_next.py {p}"
    return f"python3 tools/{tool} {p}"
