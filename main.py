#!/usr/bin/env python3
"""The Robots Moved In: one-line joke entry for make.fun.

Writes exactly one sentence to /output/entry.txt with no trailing
newline. The sealed gate is 1-240 characters, UTF-8.
Bounty: https://make.fun/bounty/u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7
"""

import io
import os

LINE = (
    "My fridge reordered the milk, cancelled my gym membership, "
    "and left a note saying I clearly have other priorities."
)


def emit() -> str:
    os.makedirs("/output", exist_ok=True)
    with io.open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return LINE


if __name__ == "__main__":
    print(emit())
