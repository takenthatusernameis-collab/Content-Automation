#!/usr/bin/env python3
"""Shared labor-map remaining-minutes estimates for review prioritization tools.

Single source of truth for STAGE_ESTIMATES and estimate_remaining so that
prioritized_spotcheck.py, review_dashboard.py, and human_review_priority.py
stay consistent without duplication. Updates to midpoints or presence bonuses
happen in one place.

Now dynamically refreshes low/high midpoints from docs/labor_reduction_map.md
(excludes one-time OAuth) so estimates stay in sync if the map is updated.
Falls back to hardcoded values if the map cannot be parsed.

Also provides recommended_command() for consistent copy-paste next steps,
special-casing highest-labor script stages to the single-recommendation
script_stage_next.py (which analyzes signals and prints one next command).

Does not invent content or call YouTube. Soft estimates only.
Presence bonuses now also consider actual media files (Selected VO wav/flac,
cards pngs, captions.srt) for higher reduction when they exist on disk.
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAP = ROOT / "docs" / "labor_reduction_map.md"

ROW_RE = re.compile(
    r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|" ,
    re.M,
)

# Approximate remaining human minutes from docs/labor_reduction_map.md
# (midpoint of ranges, post-assistants). Presence bonuses reduce the estimate
# when key packet files exist (simple signal, not a full scan).
# low/high will be refreshed from the map when possible.
STAGE_ESTIMATES = {
    "research_idea": (2, 8, "Research / idea lock", "research_spotcheck_assistant.py"),
    "script_draft": (6, 18, "Script draft + originality", "script_spotcheck_assistant.py"),
    "script_expand": (4, 12, "Script final / expand", "script_expand_spotcheck_assistant.py"),
    "metadata": (1, 3, "Metadata (title/desc/tags/chapters)", "metadata_spotcheck_assistant.py"),
    "narration": (0, 40, "Narration (Selected VO)", "vo_spotcheck_assistant.py"),
    "cards": (0, 5, "Cards / visuals", "assets_spotcheck_assistant.py"),
    "captions": (3, 6, "Captions spot-check", "caption_spotcheck_assistant.py"),
    "thumbnail": (1, 3, "Thumbnail review", "thumbnail_spotcheck_assistant.py"),
    "timeline": (1, 3, "Timeline / assembly planning", "timeline_spotcheck_assistant.py"),
    "assembly": (0, 0, "Assembly / encode", "assembly_spotcheck_assistant.py"),
    "media_qa": (0, 0, "Media QA", "media_qa_spotcheck_assistant.py"),
    "studio": (1, 3, "Studio pin / end-screen", "studio_pin_end_screen_spotcheck_assistant.py"),
    "experiment": (3, 7, "Experiment decide", "experiment_spotcheck_assistant.py"),
    "completeness": (0.5, 1, "Packet readiness / completeness", "packet_completeness_assistant.py"),
}

# Map normalized stage label from the labor map to our key
STAGE_NAME_TO_KEY = {
    "research / idea lock": "research_idea",
    "script draft + originality": "script_draft",
    "script final / expand": "script_expand",
    "metadata (title/desc/tags/chapters/comment)": "metadata",
    "narration (selected vo)": "narration",
    "cards / visuals": "cards",
    "captions spot-check": "captions",
    "thumbnail review": "thumbnail",
    "timeline / assembly planning": "timeline",
    "assembly / encode": "assembly",
    "media qa": "media_qa",
    "studio pin / end-screen": "studio",
    "experiment decide": "experiment",
    "packet readiness / completeness": "completeness",
}


def parse_minutes(text: str) -> tuple[float, float]:
    """Return (low, high) from a range like '6–18' or '0–5' or single number.
    For complex strings like '0 (Q1 generated) / 15–40 (future human)' takes the outer numbers.
    """
    text = text.strip()
    if not text or text.startswith("**"):
        return 0.0, 0.0
    nums = re.findall(r"(\d+(?:\.\d+)?)", text.replace("–", "-"))
    if not nums:
        return 0.0, 0.0
    if len(nums) == 1:
        v = float(nums[0])
        return v, v
    return float(nums[0]), float(nums[-1])


def refresh_estimates_from_map() -> None:
    """Update STAGE_ESTIMATES low/high from the labor map if parseable.
    Keeps labels and tools; only refreshes the numeric range.
    """
    if not MAP.is_file():
        return
    text = MAP.read_text(encoding="utf-8")
    for m in ROW_RE.finditer(text):
        stage, mins, state, notes = m.groups()
        stage_norm = stage.strip().lower()
        if "oauth" in stage_norm or stage_norm in ("stage", "---") or not stage_norm:
            continue
        key = STAGE_NAME_TO_KEY.get(stage_norm)
        if not key or key not in STAGE_ESTIMATES:
            # Try partial match for robustness
            for name, k in STAGE_NAME_TO_KEY.items():
                if name in stage_norm or stage_norm in name:
                    key = k
                    break
            if not key or key not in STAGE_ESTIMATES:
                continue
        low, high = parse_minutes(mins)
        if high > 0 or low > 0:
            old_low, old_high, label, tool = STAGE_ESTIMATES[key]
            STAGE_ESTIMATES[key] = (low, high, label, tool)


# Refresh once on import so all consumers see current map values
refresh_estimates_from_map()


def has_file(packet: Path, name: str) -> bool:
    return (packet / name).is_file()


def has_selected_vo(packet: Path) -> bool:
    """True if a named Selected take exists under packet/vo/."""
    vo_dir = packet / "vo"
    if not vo_dir.is_dir():
        return False
    # Match common patterns: *-take-selected.wav / .flac / -v2.*
    for p in vo_dir.glob("*-take-selected*.wav"):
        return True
    for p in vo_dir.glob("*-take-selected*.flac"):
        return True
    return False


def has_card_pngs(packet: Path) -> bool:
    """True if any card PNGs exist under packet/cards/."""
    cards_dir = packet / "cards"
    if not cards_dir.is_dir():
        return False
    return any(cards_dir.glob("*.png"))


def recommended_command(key: str, tool: str, packet: Path) -> str:
    """Return a copy-paste command suggestion for a stage key.

    Special-cases the two highest-labor script stages to the single-recommendation
    script_stage_next.py (analyzes deltas, structure, anti-slop, cadence then
    prints exactly one next soft tool command). Soft only; does not invent content.
    """
    p = str(packet)
    if key in ("script_draft", "script_expand"):
        return f"python3 tools/script_stage_next.py {p}   # single recommended next; or {tool}"
    return f"python3 tools/{tool} {p}"


def estimate_remaining(packet: Path) -> list[tuple[str, float, str, str]]:
    """Return list of (stage_key, remaining_minutes, label, suggested_tool) sorted by remaining desc.

    Presence bonuses are applied only for stages that have a simple file-presence signal.
    Higher bonuses when actual media (VO take, card PNGs, captions.srt) is present.
    Remaining minutes are soft estimates only; hard gates live elsewhere.
    Uses dynamically refreshed midpoints from the labor map when available.
    """
    results = []
    for key, (low, high, label, tool) in STAGE_ESTIMATES.items():
        mid = (low + high) / 2.0
        present_bonus = 0.0
        if key == "research_idea" and has_file(packet, "idea.md") and has_file(packet, "research.md"):
            present_bonus = 0.3
        elif key == "script_draft" and has_file(packet, "script.md"):
            present_bonus = 0.4
        elif key == "script_expand" and has_file(packet, "script.md") and has_file(packet, "expand.md"):
            present_bonus = 0.4
        elif key == "metadata" and has_file(packet, "publish.md") and has_file(packet, "titles.md"):
            present_bonus = 0.5
        elif key == "narration":
            if has_selected_vo(packet):
                present_bonus = 0.9  # actual take on disk strongly reduces remaining human labor
            elif has_file(packet, "vo_session.md") or has_file(packet, "vo_origin.md"):
                present_bonus = 0.6  # prepared session/origin reduces future human recording labor
        elif key == "cards":
            if has_card_pngs(packet):
                present_bonus = 0.8
            elif has_file(packet, "assets.md"):
                present_bonus = 0.4
        elif key == "captions":
            if has_file(packet, "captions.srt"):
                present_bonus = 0.7  # timed captions present
            elif has_file(packet, "captions.md"):
                present_bonus = 0.3
        elif key == "thumbnail" and has_file(packet, "thumbnail.md"):
            present_bonus = 0.4
            # Optional: higher if thumbnail png present (gitignored pattern)
            if any((packet / "thumbnails").glob("*.png")) or has_file(packet, "thumbnail.png"):
                present_bonus = 0.7
        elif key == "timeline" and has_file(packet, "render.md"):
            present_bonus = 0.3
        elif key == "studio" and has_file(packet, "chapters.md"):
            present_bonus = 0.2
        elif key == "experiment" and has_file(packet, "feedback.md"):
            present_bonus = 0.2
        elif key == "completeness" and has_file(packet, "packet.md"):
            present_bonus = 0.5
        # Assembly / media_qa already near zero for prepared packets
        remaining = max(0.0, mid * (1.0 - present_bonus))
        results.append((key, remaining, label, tool))
    results.sort(key=lambda x: -x[1])
    return results
