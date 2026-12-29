#!/usr/bin/env python3
"""Prioritized Thumbnail-stage action list that aggregates soft signals.

Looks for common thumbnail PNG/JPG files. Reports presence, size, dimensions,
aspect, and soft flags (missing/too_large/too_small/not_16_9/non_preferred/
below_min/unreadable). Outputs a ranked list of the top 3–5 highest-leverage
next actions with the exact tool command to run.

Soft only: no invented images, no writes, no generation, no API, no secrets.
Reduces decision labor on the Thumbnail stage (1–3 min) that feeds the publish path
by collapsing multiple sequential checks into one prioritized package.
Complements thumbnail_one_stop_guide.py and thumbnail_labor_action_plan.py.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

PREFERRED = [(1280, 720), (1920, 1080)]
MAX_BYTES = 2 * 1024 * 1024  # 2 MB YouTube limit
MIN_BYTES = 10 * 1024
ASPECT_TOL = 0.05  # ~16:9

CANDIDATES = [
    "thumbnail.png",
    "thumb.png",
    "thumbnail.jpg",
    "thumb.jpg",
    "assets/thumbnail.png",
    "cards/thumbnail.png",
]


def find_thumbnail(packet: Path) -> Path | None:
    for name in CANDIDATES:
        p = packet / name
        if p.is_file():
            return p
    for p in packet.rglob("*thumb*.png"):
        if p.is_file():
            return p
    for p in packet.rglob("*thumbnail*.png"):
        if p.is_file():
            return p
    return None


def inspect_with_pillow(path: Path) -> dict:
    try:
        from PIL import Image
        with Image.open(path) as im:
            w, h = im.size
            mode = im.mode
            aspect = w / h if h else 0
            return {"width": w, "height": h, "mode": mode, "aspect": aspect, "ok": True}
    except Exception as e:
        return {"ok": False, "error": str(e)}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Prioritized soft action list for the Thumbnail stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    path = find_thumbnail(packet)

    print("THUMBNAIL PRIORITY ACTIONS (soft ranked list; no invented images)")
    print(f"Packet: {packet}")
    print("Aggregates file presence, size, dimensions, aspect, and soft flags.")
    print("Reduces sequential check + decision labor on the Thumbnail stage that feeds the publish path.")
    print("=" * 76)
    print()

    actions: list[tuple[int, str, str]] = []  # (priority, description, tool)

    if path is None:
        actions.append((100, "Thumbnail missing — supply or generate a 1280x720 or 1920x1080 16:9 PNG under 2 MB", "python3 tools/thumbnail_one_stop_guide.py"))
    else:
        size = path.stat().st_size
        rel = path.relative_to(packet)
        if size > MAX_BYTES:
            actions.append((90, f"File too large ({size} bytes > 2 MB) — compress or re-export under limit", "python3 tools/thumbnail_labor_action_plan.py"))
        if size < MIN_BYTES:
            actions.append((80, f"File too small ({size} bytes) — ensure real image, not stub", "python3 tools/thumbnail_labor_action_plan.py"))

        info = inspect_with_pillow(path)
        if not info.get("ok"):
            actions.append((85, f"Unreadable image ({info.get('error', 'unknown')}) — re-export as valid PNG", "python3 tools/thumbnail_labor_action_plan.py"))
        else:
            w, h = info["width"], info["height"]
            aspect = info["aspect"]
            target = 16 / 9
            if abs(aspect - target) > ASPECT_TOL:
                actions.append((75, f"Aspect {aspect:.3f} not ~16:9 — crop or resize to exact 16:9", "python3 tools/thumbnail_labor_action_plan.py"))
            if (w, h) not in PREFERRED and (h, w) not in PREFERRED:
                actions.append((60, f"Size {w}x{h} not preferred — resize to 1280x720 or 1920x1080", "python3 tools/thumbnail_labor_action_plan.py"))
            if w < 1280 or h < 720:
                actions.append((70, f"Below min recommended ({w}x{h}) — resize to at least 1280x720", "python3 tools/thumbnail_labor_action_plan.py"))

    if path is not None and not any(a[0] >= 50 for a in actions):
        actions.append((20, "Technical flags clear; focus on human sensory review (clarity, text, contrast)", "python3 tools/thumbnail_spotcheck_assistant.py"))
        actions.append((10, "Confirm human approval of visual quality then proceed", "python3 tools/thumbnail_one_stop_guide.py"))

    # Sort by priority descending, take top 5
    actions.sort(key=lambda x: -x[0])
    top = actions[:5]

    print("## TOP PRIORITY ACTIONS (highest leverage first)")
    if not top:
        print("- No major soft flags. Focus on human confirmation of visual quality.")
        print(f"  next: python3 tools/thumbnail_labor_action_plan.py {packet}")
    else:
        for i, (_, desc_text, tool) in enumerate(top, 1):
            print(f"{i}. {desc_text}")
            print(f"   next: {tool} {packet}")
    print()

    print("## RECOMMENDED FULL PATH")
    print(f"- one-stop starter: python3 tools/thumbnail_one_stop_guide.py {packet}")
    print(f"- labor plan: python3 tools/thumbnail_labor_action_plan.py {packet}")
    print(f"- spotcheck: python3 tools/thumbnail_spotcheck_assistant.py {packet}")
    print()
    print("Soft only. Do not invent images. Primary remaining human gate remains OAuth secrets while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
