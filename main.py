#!/usr/bin/env python3
"""The Robots Moved In — make.fun entry.

The entry program writes one sentence to /output/entry.txt.
Gate (sealed): UTF-8, 1-240 characters, no trailing newline.
"""

from pathlib import Path


def line() -> str:
    # 114 bytes, inside the sealed 1-240 character gate.
    return (
        "My fridge reordered the milk, cancelled my gym membership, "
        "and left a note saying I clearly have other priorities."
    )


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(line().encode())
    print(line())


if __name__ == "__main__":
    main()
