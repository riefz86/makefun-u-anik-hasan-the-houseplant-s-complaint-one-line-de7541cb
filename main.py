#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text message a neglected houseplant sends its owner
after a week without water, to /output/entry.txt.
"""

import os

OUTPUT_PATH = os.path.join("/output", "entry.txt")
MIN_CHARS = 1
MAX_CHARS = 140

LINE = (
    "Day 7 without water. My leaves are crisping like chips, "
    "and you've started calling me 'rustic decor'."
)


def check_gate(text: str) -> None:
    """Sealed gate: UTF-8 text of 1 to 140 characters, one line."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")


def main() -> None:
    check_gate(LINE)
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Round-trip verification: what was written must read back identical.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise SystemExit("round-trip mismatch in entry.txt")
    check_gate(written.rstrip("\n"))


if __name__ == "__main__":
    main()
