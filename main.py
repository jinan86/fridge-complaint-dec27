"""Emit the fridge's one-line complaint about its owner."""

from pathlib import Path

ENTRY = (
    "You open me twelve times a night hoping new food spawned, "
    "then sigh at the leftovers like I forgot to buy groceries."
)
DESTINATION = Path("/output/entry.txt")


def check(line: str) -> str:
    """Return the line unchanged, or fail loudly if it breaks the rules."""
    if line.strip() == "":
        raise ValueError("complaint cannot be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("complaint must fit on one line")
    total = len(line) + 1  # the trailing line end counts too
    if total < 1 or total > 280:
        raise ValueError(f"length with line end must be 1-280, got {total}")
    line.encode("utf-8")  # must round-trip as UTF-8
    return line


def main() -> None:
    text = check(ENTRY)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
