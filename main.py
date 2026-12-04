#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — make.fun entry.

Writes one original one-sentence office joke to /output/entry.txt.
The joke is a single sentence, under 200 characters, about office life.
"""

import os

JOKE = (
    "Our office team-building exercise was just the Wi-Fi going down "
    "and thirty adults discovering each other's names for the first time."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
