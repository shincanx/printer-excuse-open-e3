#!/usr/bin/env python3
"""The Printer Excuse Open - entry 3.

Writes one excuse line for a printer that fails at the worst moment.
"""

import os

TEXT = "It printed the test page perfectly, then took one look at my boarding pass and gave up."


def main():
    line = TEXT.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
