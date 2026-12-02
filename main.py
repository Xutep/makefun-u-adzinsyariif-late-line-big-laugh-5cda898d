#!/usr/bin/env python3
"""Late Line, Big Laugh — one-line excuse for being late to work.

Writes a single short, straight-faced excuse to /output/entry.txt.
Deterministic, stdlib-only: the text is a constant, so every run
produces the exact same bytes.
"""

import os

LINE = "I got stuck in traffic behind a hearse, and it felt rude to overtake."


def main() -> None:
    # Enforce the competition's gate in-code, so a future edit that breaks
    # it fails loudly instead of silently submitting an invalid entry.
    if not (1 <= len(LINE) <= 140) or "\n" in LINE or not LINE.strip():
        raise SystemExit("entry line fails the 1-140 char single-line gate")
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate counts the file's characters (1-140),
    # and the judge reads the text exactly as written.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
