#!/usr/bin/env python3
"""One-stop soft guide for thumbnail readiness and spot-check.

Extracts thumbnail file presence, size, dimensions, aspect, mode, and flags
(missing/too_large/too_small/not_16_9/non_preferred/below_min/unreadable).
Prints a copy-paste readiness/spot-check checklist with guiding questions for
presence/generation, technical quality (size/aspect/dimensions), sensory quality
(text/contrast/clarity), and human verification.
Soft only; no invented images, no writes, no generation, no API, no secrets.

Reduces sequential tool runs and decision labor on the Thumbnail stage (1–3 min)
that feeds the publish path by delivering a complete starting package.
Complements thumbnail_full_check.py and thumbnail_labor_action_plan.py.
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
        description="One-stop soft guide for thumbnail (no invent, no write, no generate)."
    )
    parser.add_argument("packet", type=Path)
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}", file=sys.stderr)
        return 1

    print("THUMBNAIL ONE-STOP GUIDE (soft; copy-paste ready; no invented images)")
    print(f"Packet: {packet}")
    print("Combines existing state + readiness/spot-check checklist + guiding questions + next commands.")
    print("Reduces sequential runs on the Thumbnail stage that feeds the publish path.")
    print("=" * 76)
    print()

    path = find_thumbnail(packet)
    print("## EXTRACTED STATE")
    if path is None:
        print("- Thumbnail file: missing (checked common names: thumbnail.png, thumb.png, assets/thumbnail.png, etc.)")
        flags = ["missing"]
    else:
        size = path.stat().st_size
        rel = path.relative_to(packet)
        print(f"- File: {rel} ({size} bytes)")
        flags = []
        if size > MAX_BYTES:
            flags.append("too_large")
        if size < MIN_BYTES:
            flags.append("too_small")

        info = inspect_with_pillow(path)
        if info.get("ok"):
            w, h = info["width"], info["height"]
            aspect = info["aspect"]
            print(f"- Dimensions: {w}x{h}  mode={info['mode']}  aspect={aspect:.3f}")
            target = 16 / 9
            if abs(aspect - target) > ASPECT_TOL:
                flags.append("not_16_9")
            if (w, h) not in PREFERRED and (h, w) not in PREFERRED:
                flags.append("non_preferred_size")
            if w < 1280 or h < 720:
                flags.append("below_min_recommended")
        else:
            print(f"- Dimensions: unreadable ({info.get('error', 'unknown')})")
            flags.append("unreadable")

    flag_str = ", ".join(flags) if flags else "none"
    print(f"- Soft flags: {flag_str}")
    print()

    print("## THUMBNAIL CHECKLIST (paste into notes; fill only with real observations)")
    print()
    print("# Thumbnail readiness and spot-check notes")
    print()
    print("## 1. Presence and generation")
    print("- Thumbnail file present as valid PNG/JPG: [yes/no]")
    print("  Guiding questions:")
    print("  - Is a 1280x720 or 1920x1080 16:9 image under 2 MB placed in the packet?")
    print("  - Was it generated or supplied for this packet (not a generic stub)?")
    if path is None:
        print("  - Current state flagged missing.")
    print()
    print("## 2. Technical quality (size, dimensions, aspect)")
    print("- Size, dimensions, and aspect meet YouTube recommendations: [yes/no]")
    print("  Guiding questions:")
    print("  - File under 2 MB and over 10 KB?")
    print("  - Exactly or near 16:9 aspect?")
    print("  - Preferred 1280x720 or 1920x1080, not below min?")
    if any(f in flags for f in ["too_large", "too_small", "not_16_9", "non_preferred_size", "below_min_recommended", "unreadable"]):
        print("  - Current state has technical flags.")
    print()
    print("## 3. Sensory quality (text, contrast, clarity)")
    print("- Text readable, high contrast, clear composition: [yes after human review]")
    print("  Guiding questions:")
    print("  - Is on-thumbnail text short, accurate, and high-contrast?")
    print("  - Does the composition draw the eye and match the video hook?")
    print("  - Free of low-quality artifacts, blur, or misleading elements?")
    print()
    print("## 4. Human verification")
    print("- Thumbnail quality approved for publish: [yes]")
    print("- Ready to advance: [only after human confirmation]")
    print()

    print("## SOFT READINESS HINTS")
    print("- Do not invent images, commit binary thumbnails, or treat a report as proof of visual readiness.")
    print("- Sensory quality (clarity, text, contrast) remains human.")
    print("- Primary remaining step is still the human OAuth while STALL_OAUTH_IDLE.")
    print()

    print("## RECOMMENDED NEXT")
    p = str(packet)
    print(f"- full check: python3 tools/thumbnail_full_check.py {p}")
    print(f"- labor plan: python3 tools/thumbnail_labor_action_plan.py {p}")
    print(f"- structured list: python3 tools/thumbnail_spotcheck_assistant.py {p}")
    if path is None or flags:
        print("- supply or regenerate a valid 1280x720 / 1920x1080 16:9 PNG under 2 MB if flagged")
    print(f"- or single next: python3 tools/next_best_action.py {p}")
    print()
    print("Fill the checklist only with real observations after inspection.")
    print("Do not invent images. Primary remaining step remains the human OAuth while STALL_OAUTH_IDLE.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
