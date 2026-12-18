#!/usr/bin/env python3
"""Write a one-line status update from an agent stuck on day three."""

import os

LINE = (
    "Day three update: the five-minute task and I share a calendar, "
    "a toothbrush, and joint custody of the deadline."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
