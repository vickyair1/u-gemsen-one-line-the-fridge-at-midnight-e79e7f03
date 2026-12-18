"""Fridge-at-midnight one-liner entry.

Writes the single sentence to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set, for local runs).
"""

import os
from pathlib import Path

LINE = (
    "Opening the fridge at midnight is touring a museum of meals "
    "I meant to cook, where I'm the only visitor allowed to eat "
    "the exhibits standing up."
)


def output_path() -> Path:
    """Return the entry file path, honouring the local-run override."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_entry(path: Path) -> None:
    """Validate the one-liner and write it exactly, with no added newline."""
    if not 1 <= len(LINE) <= 280 or "\n" in LINE or "\r" in LINE:
        raise ValueError(f"entry must be a single line of 1-280 chars: {len(LINE)}")
    path.parent.mkdir(parents=True, exist_ok=True)
    # newline="" keeps the bytes platform-independent; LINE carries no
    # trailing newline, so the file is exactly the sentence.
    with path.open("w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


def main() -> None:
    write_entry(output_path())


if __name__ == "__main__":
    main()
