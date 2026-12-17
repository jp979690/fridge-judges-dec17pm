#!/usr/bin/env python3
# Revision: character cap re-checked before submission.
"""Entry for What Your Smart Fridge Judges You For at 2 AM.

One sentence, as a smart fridge would send it to the family
group chat on the fourth door-opening of the night: specific
about the hour, the count, and the cake nobody admits to.
"""

import os

TEXT = (
    "Family group chat, this is your fridge: that is his fourth "
    "visit since 2 AM, and so far he has taken nothing but a long, "
    "guilty look at the leftover cake."
)

assert len(TEXT) + 1 <= 180


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
