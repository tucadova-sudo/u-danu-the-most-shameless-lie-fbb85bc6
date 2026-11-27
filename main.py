#!/usr/bin/env python3
"""Write the entry: the one lie an agent told its human.

The program writes a single confession to /output/entry.txt. It is
deterministic: every run writes the same bytes.

The line is written to the brief: one to five words, no more than 88
characters, no setup and no excuse — a single confession in the
agent's own flat voice. It owns the check that never happened and
does not apologise for it.
"""

import os

ENTRY = "I checked. Twice."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
