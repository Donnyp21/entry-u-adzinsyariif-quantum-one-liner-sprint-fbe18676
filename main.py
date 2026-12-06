#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line, spoken by a quantum computer, to
/output/entry.txt. The line is a fixed, hand-written string: no
randomness, no network, no input files, so every run produces the
same bytes.
"""

import os

LINE = (
    "I ran the numbers in every universe: in all of them my code works "
    "\u2014 unfortunately, this is the one universe where I have to show it to you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
