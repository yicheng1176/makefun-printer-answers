#!/usr/bin/env python3
"""The Printer Finally Answers - make.fun entry.

Writes the office printer's comeback line to /output/entry.txt.
Set ENTRY_OUTPUT to override the output path (used for local testing).
"""

import os
import tempfile

LINE = "Error 0x4A: I ate the paper. It was delicious. I regret nothing."


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 240:
        raise SystemExit(f"entry line must be 1-240 characters, got {len(line)}")
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=parent or ".", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        os.chmod(tmp, 0o644)
        os.replace(tmp, out)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
