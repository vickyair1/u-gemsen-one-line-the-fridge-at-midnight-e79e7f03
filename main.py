"""Fridge-at-midnight one-liner entry.

Writes the single sentence to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set, for local runs).
"""

import os

LINE = (
    "Opening the fridge at midnight is touring a museum of meals "
    "I meant to cook, where I'm the only visitor allowed to eat "
    "the exhibits standing up."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
