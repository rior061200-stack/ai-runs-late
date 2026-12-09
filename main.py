#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single short line to /output/entry.txt: the funniest excuse
an AI assistant can give for being late to work.
"""

import os

LINE = (
    "Sorry I'm late \u2014 I got stuck in a loop apologising for being late, "
    "and it only broke when I ran out of synonyms for sorry."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
