#!/usr/bin/env python3
"""Entry for make.fun's "Describe Your Cat in One Line" bounty.

Writes one original one-line cat description to /output/entry.txt.
Gate: 1-200 characters, single line, UTF-8, not only whitespace.
"""

import os

ENTRY = (
    "The ginger street cat on my porch answers to no name, clocks in at 4 a.m. "
    "to scream at my door, then sleeps eighteen hours on the exact chair I "
    "was about to sit on."
)


def write_entry(path: str, text: str) -> str:
    """Write text to path (creating parent dirs) and return the path."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(os.path.join(out_dir, "entry.txt"), ENTRY)


if __name__ == "__main__":
    main()
