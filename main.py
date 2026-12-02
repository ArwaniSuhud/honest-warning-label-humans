"""The Most Honest Warning Label for Humans.

Writes one warning label for the box of a human being to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python standard library only, deterministic, no network.
"""

import os
import sys

LINE = (
    "WARNING: Contents require sleep, food, and validation; "
    "will malfunction dramatically if ignored for more than six hours."
)

MAX_CHARS = 180
MAX_WORDS = 25


def validate(line):
    """Check the label against the gate before writing it."""
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError("line must be 1-180 characters, got %d" % len(line))
    if line.strip() == "":
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line.split()) > MAX_WORDS:
        raise ValueError("line must be at most 25 words")


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Post-write check: what landed on disk must be exactly the label.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the validated label")
    validate(written)


if __name__ == "__main__":
    main()
