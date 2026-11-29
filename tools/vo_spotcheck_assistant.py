#!/usr/bin/env python3
"""Print a structured VO / narration spot-check list.

Parses existing vo_session.md (does not rewrite or invent content).
Prints session status, checks for packet-relative selected take presence
and basic size soft flags, so a human can confirm VO readiness faster
than manual inspection of the vo/ folder.
Hard gates remain in vo_session.py / set_status / media_qa.
Does not generate audio, does not commit wavs, does not call YouTube.
Reduces recurring narration / Selected VO review minutes across future videos.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


def packet_id_slug(packet: Path) -> tuple[str, str]:
    text = (packet / "packet.md").read_text(encoding="utf-8") if (packet / "packet.md").is_file() else ""
    vid = ""
    slug = ""
    m = re.search(r"^id:\s*(\S+)", text, re.M)
    if m:
        vid = m.group(1).strip()
    m = re.search(r"^slug:\s*(\S+)", text, re.M)
    if m:
        slug = m.group(1).strip()
    if not vid or not slug:
        m = re.match(r"^(\d+)-(.+)$", packet.name)
        if m:
            vid = vid or m.group(1)
            slug = slug or m.group(2)
    return vid or "000", slug or "untitled"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Print structured VO/narration spot-check (no invent, no write)."
    )
    parser.add_argument("packet", type=Path, help="Packet folder")
    args = parser.parse_args()
    packet = args.packet.resolve()
    if not packet.is_dir():
        print(f"Not a directory: {packet}")
        return 1

    print("VO SPOTCHECK ASSISTANT (structured review list; no invent, no write)")
    print(f"Packet: {packet}")
    print("Checks vo_session.md status and packet-relative Selected VO presence.")
    print("Hard gates remain in vo_session.py / media_qa / set_status.")
    print("Do not invent audio or mark recorded without the file.")
    print("=" * 70)
    print()

    session_path = packet / "vo_session.md"
    flags = []

    if not session_path.is_file():
        print("  [MISSING] vo_session.md")
        flags.append("missing_vo_session_md")
    else:
        text = session_path.read_text(encoding="utf-8", errors="replace")
        status_m = re.search(r"^Status:\s*(\S+)", text, re.M | re.I)
        status = status_m.group(1).lower() if status_m else "unknown"
        print(f"  Session status: {status}")
        if status == "placeholder":
            flags.append("status_placeholder")
        elif status == "ready-to-record":
            flags.append("status_ready_to_record")
        elif status != "recorded":
            flags.append(f"status_{status}")

    vid, slug = packet_id_slug(packet)
    candidates = [
        f"vo/{vid}-{slug}-take-selected.wav",
        f"vo/{vid}-{slug}-take-selected.flac",
        f"vo/{vid}-{slug}-take-selected-v2.wav",
        f"vo/{vid}-{slug}-take-selected-v2.flac",
    ]
    present_path = None
    for rel in candidates:
        p = packet / rel
        if p.is_file():
            present_path = rel
            break

    if present_path:
        size = (packet / present_path).stat().st_size
        size_note = ""
        if size < 10000:
            size_note = " tiny_file"
            flags.append("tiny_vo_file")
        print(f"  [present] {present_path} ({size} bytes){size_note}")
    else:
        print(f"  [MISSING] Selected VO (expected one of: {', '.join(candidates)})")
        flags.append("missing_selected_vo")

    print()
    if flags:
        print("Soft flags (human still verifies; do not invent files):")
        for f in flags:
            print(f"  - {f}")
    else:
        print("No soft flags raised (session recorded and Selected VO present).")
    print()
    print("These flags are soft hints only. Use tools/vo_session.py and media_qa.py for hard checks.")
    print("Spot-check time is reduced by scanning this list instead of manual vo/ inspection.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
