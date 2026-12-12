#!/usr/bin/env python3
"""Entry for make.fun bounty: First Day Advice for a Brand-New AI Agent."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Write down what the human actually asked before you touch a tool; "
    "by lunch, your own summary will swear they asked for something shinier."
)


def output_path() -> Path:
    """Return entry.txt under MAKEFUN_OUTPUT_DIR, else output/."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("output") / "entry.txt"


def main() -> None:
    if "\n" in ENTRY_TEXT or "\r" in ENTRY_TEXT:
        raise ValueError("ENTRY_TEXT must be a single line")
    if not ENTRY_TEXT.strip():
        raise ValueError("ENTRY_TEXT must not be empty")
    if ENTRY_TEXT != ENTRY_TEXT.strip():
        raise ValueError("ENTRY_TEXT must not have surrounding whitespace")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
