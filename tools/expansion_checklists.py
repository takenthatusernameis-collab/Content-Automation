#!/usr/bin/env python3
"""Shared mechanism-grounded expansion checklist elements for script tools.

Single source of truth for concrete non-invented suggestions (worked example,
distinction, operational test, failure-mode) used by script_labor_action_plan.py,
script_expansion_workspace.py, and related coaches. Soft informational only.
Does not invent spoken lines or write files.
"""

from __future__ import annotations


def _short_mech(mech: str, max_words: int = 16) -> str:
    """Return a readable short form of the mechanism for insertion into suggestions.
    Prefers whole words; falls back to the written default.
    """
    text = (mech or "the written default").strip().rstrip(".")
    words = text.split()
    if len(words) <= max_words:
        return text
    return " ".join(words[:max_words]) + "..."


def checklist_for(heading: str, mech: str) -> list[str]:
    """Mechanism-grounded expansion elements for a SHORT section. No invented lines."""
    base = _short_mech(mech)
    h = heading.lower()
    if "hook" in h:
        return [
            f"A sharp statement of the {base} as the real problem (not the surface feeling or mood).",
            "One concrete scene of the stall starting before any work begins.",
            "The cheap fix that replaces waiting for motivation or readiness.",
        ]
    if "payoff" in h:
        return [
            f"The concrete default the viewer will have after using the {base}.",
            "What changes the next morning when the cue or first action is already decided.",
            "A short distinction between waiting for the mood vs. starting from the written default.",
        ]
    if "cta" in h or "call to action" in h:
        return [
            f"The exact assignment: write or confirm the {base} before closing the video.",
            "Where to place the cue so it is visible the next day on a device or note the viewer already uses.",
            "What to track the next day (starts completed, not how the viewer felt).",
        ]
    if "install" in h or "beat 1" in h:
        return [
            f"One worked example of writing the {base} at the top of the open list before scrolling.",
            "A distinction between reopening the whole page vs. finishing the first two minutes.",
            "The exact file or note location the viewer already has.",
        ]
    if "place" in h or "cue" in h or "beat 2" in h:
        return [
            f"Where the written {base} lives so the reopen ends (sticky, note app, top of document).",
            "A short scene of the stall starting when the cue is missing.",
            "One physical or file action the viewer can finish in under two minutes.",
        ]
    if "test" in h or "beat 3" in h:
        return [
            f"An operational check the viewer can run the same day using the {base}.",
            "What success looks like (the stall does not reopen).",
            "A failure signal if the test is skipped.",
        ]
    if "failure" in h or "beat 4" in h:
        return [
            f"What repeats when the {base} is absent: the list stays the whole page, the next action stays unnamed.",
            "A concrete scene of the delay starting again.",
            "The missing cue that would have ended the reopen.",
        ]
    if "keep" in h or "beat 5" in h:
        return [
            f"How the constraint of the {base} stays after the first install (not pep).",
            "One way the cue remains visible on the device or in the file the viewer already uses.",
            "What changes if the default is removed.",
        ]
    return [
        f"One concrete worked example of the {base} on this packet's stall.",
        "A distinction or operational test the viewer can run the same day.",
        "A short failure-mode scene when the mechanism is absent.",
    ]
