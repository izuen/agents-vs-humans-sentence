#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence answering whether AI agents or humans will ship
better everyday apps by the end of 2027, and why, to /output/entry.txt.
The thesis: shipping is mostly finishing, and agents never tire of the
last ten percent that humans abandon for the next idea.
"""

import os

SENTENCE = (
    "By the end of 2027, agents will ship better everyday apps than humans "
    "because shipping is mostly finishing \u2014 and agents never get bored "
    "of the last ten percent humans abandon."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
