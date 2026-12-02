#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun bounty entry.

Writes one line to /output/entry.txt: a programmer's horoscope for the
week ahead. Deterministic: the same line every run.
"""

import os

ENTRY_NAME = "u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7"

HOROSCOPE_LINE = (
    "This week the stars align your pull requests: a reviewer you have "
    "never met approves in minutes, then asks who wrote the bug you "
    "just fixed."
)

MAX_ENTRY_CHARS = 159  # RULES.txt gate for this bounty: 1 to 159 chars.


def build_entry() -> str:
    """Return the single horoscope line, enforcing the 159-char gate.

    The gate checks /output/entry.txt: UTF-8 text of 1 to 159
    characters, not only white space, and a single line.
    """
    line = HOROSCOPE_LINE.strip()
    if not line:
        raise ValueError("entry is empty or only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, outside the 1-{MAX_ENTRY_CHARS} range"
        )
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry() + "\n")


if __name__ == "__main__":
    main()
