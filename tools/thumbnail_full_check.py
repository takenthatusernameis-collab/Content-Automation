#!/usr/bin/env python3
"""Soft combined thumbnail check: extraction, size/dimension/aspect flags, next actions.

Looks for common thumbnail PNG/JPG files in the packet.
Extracts file size, dimensions, aspect, mode; flags missing/too_large/too_small/not_16_9/non_preferred/below_min/unreadable;
summarizes, and prints recommended next tools.
Soft only; no invented content, no writes, no secrets.
Reduces thumbnail review labor (1–3 min) that feeds the publish path.
Complements thumbnail_labor_action_plan.py and thumbnail_spotcheck_assistant.py.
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
        description="Soft combined thumbnail check: extraction, size/dimension flags, next actions (no invent)"
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("THUMBNAIL FULL CHECK (soft; extraction + size/dimension/aspect flags + next actions)")
    print(f"Packet: {packet}")
    print("Combines file extraction, size/dimension/aspect flags, summary, and next-tool recommendations.")
    print("Complements thumbnail_labor_action_plan.py and thumbnail_spotcheck_assistant.py. Use before publish prep.")
    print("=" * 76)
    print()

    path = find_thumbnail(packet)
    if path is None:
        print("## THUMBNAIL FILE: missing")
        print("(checked common names: thumbnail.png, thumb.png, assets/thumbnail.png, etc.)")
        print()
        print("## FLAGS")
        print("- missing")
        print()
        print("## RECOMMENDED NEXT")
        p = str(packet)
        print(f"- labor plan: python3 tools/thumbnail_labor_action_plan.py {p}")
        print(f"- spotcheck: python3 tools/thumbnail_spotcheck_assistant.py {p}")
        print("- place a 1280x720 or 1920x1080 16:9 PNG under 2 MB")
        print()
        print("Human verifies sensory quality. Do not invent images.")
        print("Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
        return 0

    size = path.stat().st_size
    rel = path.relative_to(packet)
    print(f"## SOURCE: {rel} ({size} bytes)")
    print()

    flags = []
    if size > MAX_BYTES:
        flags.append("too_large")
    if size < MIN_BYTES:
        flags.append("too_small")

    info = inspect_with_pillow(path)
    summary = {"size": size, "path": str(rel)}
    if info.get("ok"):
        w, h = info["width"], info["height"]
        aspect = info["aspect"]
        summary["width"] = w
        summary["height"] = h
        summary["aspect"] = round(aspect, 3)
        summary["mode"] = info["mode"]
        target = 16 / 9
        if abs(aspect - target) > ASPECT_TOL:
            flags.append("not_16_9")
        if (w, h) not in PREFERRED and (h, w) not in PREFERRED:
            flags.append("non_preferred_size")
        if w < 1280 or h < 720:
            flags.append("below_min_recommended")
    else:
        flags.append("unreadable")
        summary["error"] = info.get("error", "unknown")

    print("## EXTRACTED SUMMARY")
    print(f"- Size: {size} bytes")
    if "width" in summary:
        print(f"- Dimensions: {summary['width']}x{summary['height']}")
        print(f"- Aspect: {summary['aspect']}")
        print(f"- Mode: {summary['mode']}")
    else:
        print(f"- Dimensions: unreadable ({summary.get('error', '')})")
    print()

    print("## FLAGS")
    if flags:
        for f in flags:
            print(f"- {f}")
    else:
        print("- No strong size/dimension/aspect flags")
    print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    if flags:
        print(f"- labor plan: python3 tools/thumbnail_labor_action_plan.py {p}")
        print(f"- spotcheck: python3 tools/thumbnail_spotcheck_assistant.py {p}")
    print("- re-run this after edits")
    print()
    print("Human verifies sensory quality (clarity, text, contrast). Do not invent images.")
    print("Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
