#!/usr/bin/env python3
"""Instant noodles one-line Yelp review entry for make.fun."""
import os
from pathlib import Path

RATING = "1 star."
SCENE = "Third packet this week, 2:14am, eaten from the chipped mug he swore he'd wash Sunday"
TURN = "he calls it a 'cheat meal,' but I'm the only one here who showed up for him."
ENTRY = f"{RATING} {SCENE} — {TURN}"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
