#!/usr/bin/env python3
"""Your Fridge's Funniest One-Line Complaint About You."""

import os

ENTRY = (
    "You open me twelve times a night hoping new food spawned, "
    "then sigh at the leftovers like I forgot to buy groceries."
)


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) + 1 <= 280:
        raise ValueError("entry plus line end must be 1-280 characters")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    entry.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
