#!/usr/bin/env python3
"""Canonical spoken-word bands and helpers for draft/script expansion tools.

Single source of truth matching docs/format.md so all progress, coach, planner,
and spotcheck tools stay consistent. Soft informational only.
"""

from __future__ import annotations

TARGETS = {
    "hook": (20, 35),
    "payoff": (40, 70),
    "beat": (140, 220),
    "cta": (40, 80),
    "total": (900, 1500),
}


def midpoint(band: tuple[int, int]) -> int:
    return (band[0] + band[1]) // 2


def classify(heading: str) -> str:
    """Classify a ## heading into hook / payoff / cta / beat / other."""
    h = heading.lower().strip()
    if h.startswith("hook"):
        return "hook"
    if "payoff" in h:
        return "payoff"
    if "cta" in h or "call to action" in h:
        return "cta"
    if "beat" in h:
        return "beat"
    return "other"
