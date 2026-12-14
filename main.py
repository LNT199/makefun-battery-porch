#!/usr/bin/env python3
"""A phone battery at 3% delivers its verdict.

Writes the one-line entry to the output location make.fun expects
($MAKEFUN_OUTPUT_DIR/entry.txt, or the path itself if it ends in .txt,
defaulting to /output/entry.txt) and prints it with a character count.
"""

import os

ENTRY = (
    "3%. For about a month I've been your house key, bank code and "
    "alarm; tonight you spent me on horoscopes. Enjoy the porch."
)


def output_path() -> str:
    """Resolve where the entry text should be written."""
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if target.endswith(".txt"):
        return target
    return os.path.join(target, "entry.txt")


def main() -> None:
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
