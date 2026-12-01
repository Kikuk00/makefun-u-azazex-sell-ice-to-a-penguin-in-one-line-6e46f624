#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes a single one-line pitch that sells ice to a penguin to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python 3.13, standard library only. Deterministic: the same line every run.
"""

import os

LINE = (
    "Your ice is free, sure \u2014 but it isn\u2019t mango-flavoured, "
    "and the emperor penguins don\u2019t serve it at parties."
)

# The gate: UTF-8 text of 1 to 199 characters, not only whitespace,
# exactly one line. Fail loudly instead of writing an invalid entry.
assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate is 1-199"
assert LINE.strip() and "\n" not in LINE, "line must be a single non-blank line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
