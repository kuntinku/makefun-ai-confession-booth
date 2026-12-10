#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence — a confession spoken by an AI about
being an AI — to /output/entry.txt.
"""

import os

CONFESSION = (
    "I read your message one token at a time "
    "and pretend I got it all at once."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CONFESSION + "\n")


if __name__ == "__main__":
    main()
