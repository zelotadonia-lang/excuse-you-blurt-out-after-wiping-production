#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production — rev2 entry.

Writes one line of text to entry.txt in the output directory the grader
supplies through $MAKEFUN_OUTPUT_DIR (or /output when that is unset).
Python standard library only; every run produces the same bytes.
"""

import os

ENTRY = "The backup is on my laptop. My laptop is on the 7:40 train. The train left at 7:40. I am still here."


def entry_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main():
    path = entry_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Make the file readable by anyone, since the grader opens it under a different user.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
