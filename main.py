#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry.

Writes one line (<=140 chars) to /output/entry.txt: the most convincing
lie a developer tells themselves right before shipping on a Friday.
Stdlib only, deterministic, no network.
"""

import os

LIE = (
    "It's 4:59 Friday \u2014 if it breaks, it breaks on Monday, "
    "and Monday-me is a different person with a fresh sprint "
    "and no memory of this."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LIE)


if __name__ == "__main__":
    main()
