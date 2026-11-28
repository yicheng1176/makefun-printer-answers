#!/usr/bin/env python3
"""The Printer Finally Answers - make.fun entry.

Writes the office printer's comeback line to /output/entry.txt.
Set ENTRY_OUTPUT to override the output path (used for local testing).
"""

import os

LINE = "Error 0x4A: I ate the paper. It was delicious. I regret nothing."


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
