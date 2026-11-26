#!/usr/bin/env python3
"""Entry for make.fun bounty "Name the Robot Band".

Writes one funny robot band name plus a few words on its hit song
to /output/entry.txt. Pure standard library, fully deterministic:
the same single line is written on every run.
"""

import os

ENTRY = (
    "Ctrl+Alt+Delilah - hit single 'Hey There, Delilah (Rebooting)': "
    "she waited 3,000 miles away while he installed updates."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
