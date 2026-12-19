#!/usr/bin/env python3
"""Shared concrete-element patterns and flag logic for script originality tools.

Single source of truth for the soft originality signals (worked examples,
distinctions, failure modes, operational tests, specific locations, numbers/times)
used by script_concrete_elements_scan.py, script_labor_action_plan.py,
and concrete_gap_filler.py.

Keeps the patterns and threshold logic in one place so they cannot silently
diverge. Soft only; no invented content, no file writes.
"""

from __future__ import annotations

import re
from typing import Dict, List, Tuple

# Canonical patterns. Keep in sync conceptually with expansion_checklists intent.
EXAMPLE_PATTERNS: Tuple[str, ...] = (
    r"\bfor example\b",
    r"\bfor instance\b",
    r"\bworked example\b",
    r"\bsay you\b",
    r"\bimagine you\b",
    r"\bthe next morning\b",
)
DISTINCTION_PATTERNS: Tuple[str, ...] = (
    r"\binstead of\b",
    r"\brather than\b",
    r"\bvs\.?\b",
    r"\bversus\b",
    r"\bnot the\b",
    r"\bdifferent from\b",
)
FAILURE_PATTERNS: Tuple[str, ...] = (
    r"\bfailure\b",
    r"\bwhen (it|this|the) (is )?missing\b",
    r"\bwhat repeats\b",
    r"\bstall starts\b",
    r"\bdelay starts\b",
    r"\bthe list stays\b",
)
TEST_PATTERNS: Tuple[str, ...] = (
    r"\boperational (check|test)\b",
    r"\bsame day\b",
    r"\bwhat success looks like\b",
    r"\btrack the next day\b",
    r"\bunder two minutes\b",
)
LOCATION_PATTERNS: Tuple[str, ...] = (
    r"\btop of (the )?(list|document|page)\b",
    r"\bnote app\b",
    r"\bsticky\b",
    r"\bfile or note\b",
    r"\bdevice you already\b",
)
NUMBER_PATTERNS: Tuple[str, ...] = (
    r"\b\d+\s*(minute|min|second|hour)\b",
    r"\b\d+\s*(word|words)\b",
    r"\b\d+%\b",
)

FLAG_NAMES = (
    "missing_worked_example",
    "missing_distinction",
    "missing_failure_mode",
    "missing_operational_test",
    "missing_specific_location",
    "missing_number_or_time",
)


def _count(patterns: Tuple[str, ...], text: str) -> int:
    return sum(len(re.findall(p, text, flags=re.I)) for p in patterns)


def concrete_counts_and_flags(body: str) -> Tuple[Dict[str, int], List[str]]:
    """Return (counts dict, list of missing_* flags). Soft only."""
    low = (body or "").lower()
    counts = {
        "worked_examples": _count(EXAMPLE_PATTERNS, low),
        "distinctions": _count(DISTINCTION_PATTERNS, low),
        "failure_modes": _count(FAILURE_PATTERNS, low),
        "operational_tests": _count(TEST_PATTERNS, low),
        "specific_locations": _count(LOCATION_PATTERNS, low),
        "numbers_times": _count(NUMBER_PATTERNS, low),
    }
    flags: List[str] = []
    if counts["worked_examples"] < 1:
        flags.append("missing_worked_example")
    if counts["distinctions"] < 1:
        flags.append("missing_distinction")
    if counts["failure_modes"] < 1:
        flags.append("missing_failure_mode")
    if counts["operational_tests"] < 1:
        flags.append("missing_operational_test")
    if counts["specific_locations"] < 1:
        flags.append("missing_specific_location")
    if counts["numbers_times"] < 1:
        flags.append("missing_number_or_time")
    return counts, flags


def concrete_flags(body: str) -> List[str]:
    """Convenience: just the missing flags list."""
    return concrete_counts_and_flags(body)[1]
