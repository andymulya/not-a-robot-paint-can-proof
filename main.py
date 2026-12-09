"""Twelve Steps to the Garage — a human proof, for make.fun.

Standard library only, fully deterministic. Exactly 25 words, one
sentence, with a concrete lazy-human scar no agent would invent.
"""

import os
from pathlib import Path

LINE = (
    "I still have a scar from trying to open a paint can with a spoon "
    "because the screwdriver was in the garage, twelve steps away."
)
MAX_CHARS = 250


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-{MAX_CHARS}")
    if len(LINE.split()) > 25:
        raise ValueError("line must be at most 25 words")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
