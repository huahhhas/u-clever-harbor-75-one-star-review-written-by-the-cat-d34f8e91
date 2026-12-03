#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes the funniest one-star review a house cat would leave for its
owner's work-from-home setup to /output/entry.txt.
Standard library only.
"""

import os

REVIEW = (
    "One star. Human swapped my sunny spot for a glowing rectangle, "
    "shooed me off the keyboard. Rent paid in naps. Eviction served."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
