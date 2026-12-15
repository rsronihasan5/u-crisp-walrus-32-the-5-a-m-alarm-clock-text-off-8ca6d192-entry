#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off — one-line entry, written from scratch."""
import os
from pathlib import Path

TEXT = "Hey. It's 5. Your bed is lying to you, your blanket is an accomplice, and I'm the only honest one here."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
