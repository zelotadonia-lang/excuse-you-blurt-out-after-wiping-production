#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes the single entry line to entry.txt inside the output directory
the grader provides ($MAKEFUN_OUTPUT_DIR, falling back to /output).
Standard library only; the output is byte-identical on every run.
"""

import os

ENTRY = "I dropped prod at 9:04, restored the March backup, and now our users are back, all fourteen thousand of them, from March."


def entry_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main():
    path = entry_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # The grader reads the file as another user, so leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
