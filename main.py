#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a neglected houseplant sends its owner
after a week without water, to /output/entry.txt.
"""

import os

LINE = (
    "Day 7 without water. My leaves are crisping like chips, "
    "and you've started calling me 'rustic decor'."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
