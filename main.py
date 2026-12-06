#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off.

Writes one original one-sentence office joke to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, no arguments,
no network, no input files.
"""

import os

JOKE = (
    "Our printer only jams on urgent documents, which is how I know "
    "it has a better sense of timing than our project manager."
)


def main() -> int:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
