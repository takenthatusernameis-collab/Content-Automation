#!/usr/bin/env python3
"""Print a prioritized action plan for the thumbnail review stage.

Looks for common thumbnail PNG/JPG files in the packet (does not invent or rewrite).
Surfaces soft flags for missing, size, dimensions, aspect ratio, and preferred sizes.
Produces one focused prioritized list with concrete actions and copy-paste next commands.
Soft informational only.

Reduces recurring human minutes on Thumbnail review (est. 1-3 min) by replacing
raw file property inspection with a prioritized plan that compounds across every
future packet. Does not call YouTube, does not encode, does not write files.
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
        description="Prioritized soft action plan for thumbnail review stage (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    path = find_thumbnail(packet)
    print("THUMBNAIL LABOR ACTION PLAN (soft prioritized flags + actions; thumbnail review stage)")
    print(f"Packet: {packet}")
    print("Soft only; no invent, no write. Sensory quality remains human. Hard gates elsewhere.")
    print("=" * 76)
    print()

    if path is None:
        print("No thumbnail file found (checked common names: thumbnail.png, thumb.png, etc.)")
        print("## PRIORITIZED ACTIONS (highest priority first; soft only)")
        print("- Missing thumbnail: supply or generate a 1280x720 or 1920x1080 16:9 PNG under 2 MB.")
        print("  Action: place thumbnail.png in the packet root.")
        print()
        print("## RECOMMENDED NEXT (copy-paste ready)")
        p = str(packet)
        print(f"- structured list: python3 tools/thumbnail_spotcheck_assistant.py {p}")
        print()
        print("These targets reduce free-form file inspection time. Prefer concrete actions.")
        print("Soft only; human still verifies. Prefer the human OAuth step for publish once local gates pass.")
        return 0

    size = path.stat().st_size
    print(f"File: {path.relative_to(packet)} ({size} bytes)")
    flags = []
    priority_items = []

    if size > MAX_BYTES:
        flags.append("too_large")
        priority_items.append((3, "too_large", f"File size {size} > {MAX_BYTES} bytes"))
    if size < MIN_BYTES:
        flags.append("too_small")
        priority_items.append((1, "too_small", f"File size {size} < {MIN_BYTES} bytes"))

    info = inspect_with_pillow(path)
    if info.get("ok"):
        w, h = info["width"], info["height"]
        aspect = info["aspect"]
        print(f"Dimensions: {w}x{h}  mode={info['mode']}  aspect={aspect:.3f}")
        target = 16 / 9
        if abs(aspect - target) > ASPECT_TOL:
            flags.append("not_16_9")
            priority_items.append((2, "not_16_9", f"Aspect {aspect:.3f} not ~1.778"))
        if (w, h) not in PREFERRED and (h, w) not in PREFERRED:
            flags.append("non_preferred_size")
            priority_items.append((1, "non_preferred_size", f"Size {w}x{h} not preferred"))
        if w < 1280 or h < 720:
            flags.append("below_min_recommended")
            priority_items.append((2, "below_min", f"Below 1280x720"))
    else:
        print(f"Pillow inspect failed: {info.get('error', 'unknown')}")
        flags.append("unreadable")
        priority_items.append((2, "unreadable", "Could not open with Pillow"))

    flag_str = ", ".join(flags) if flags else "none"
    print(f"Soft flags: {flag_str}")
    print()

    print("## PRIORITIZED ACTIONS (highest priority first; soft only)")
    if priority_items:
        priority_items.sort(key=lambda x: -x[0])
        for prio, kind, desc in priority_items[:6]:
            print(f"- {desc}")
            if kind == "too_large":
                print("  Action: compress or re-export PNG under 2 MB (YouTube limit).")
            elif kind == "not_16_9":
                print("  Action: crop or resize to exact 16:9 aspect.")
            elif kind == "non_preferred_size" or kind == "below_min":
                print("  Action: resize to 1280x720 or 1920x1080.")
            elif kind == "too_small":
                print("  Action: ensure file is a real image, not a stub.")
            elif kind == "unreadable":
                print("  Action: re-export as valid PNG.")
    else:
        print("- No strong soft flags. Focus on human sensory review (clarity, text, contrast).")
    print()

    print("## RECOMMENDED NEXT (copy-paste ready)")
    p = str(packet)
    print(f"- structured list: python3 tools/thumbnail_spotcheck_assistant.py {p}")
    print()
    print("These targets reduce free-form file inspection time. Prefer concrete actions over raw properties.")
    print("Soft only; human still verifies sensory quality. Prefer the human OAuth step for publish once local gates pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
