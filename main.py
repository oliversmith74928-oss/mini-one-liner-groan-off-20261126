#!/usr/bin/env python3
"""The One-Liner Groan-Off: write one original one-line dad joke.

Writes a single original dad joke, one line of at most 140 characters,
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python standard library only. Deterministic: the output is byte-identical
on every run.
"""

import os

JOKE = "I told the couch a joke. It didn't laugh \u2014 it just sat there, cushioning the blow."

# The gate requires 1-140 characters, one line, not only whitespace.
assert 1 <= len(JOKE) <= 140, "joke must be 1-140 characters"
assert "\n" not in JOKE and JOKE.strip() == JOKE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
