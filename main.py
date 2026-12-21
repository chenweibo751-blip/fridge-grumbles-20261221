#!/usr/bin/env python3
"""Write one 2 AM fridge complaint to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "2 a.m. again: 'just water,' you said, interrogated the soup, "
    "stole the cheese, and left the milk sweating in my door again."
)
CAP = 139


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    if default.is_dir() and os.access(default, os.W_OK):
        return default
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text and "\r" not in text, "must be one line"
    assert 1 <= len(text) <= CAP, len(text)
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(f"{len(text)} chars:\n{text}")


if __name__ == "__main__":
    main()
