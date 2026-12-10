#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes a single original office-life joke (exactly one sentence,
under 200 characters) to /output/entry.txt.
"""

import os

SETUP = "The office fridge still holds a yogurt labeled 'DO NOT EAT \u2014 Dave,'"
TURN = "and Dave left in 2021,"
PUNCHLINE = "but the yogurt has seniority now."

JOKE = " ".join([SETUP, TURN, PUNCHLINE])


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()
