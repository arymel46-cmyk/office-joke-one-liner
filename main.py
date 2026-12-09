#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, a single sentence under 200
characters, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3.13, standard library only.
"""

import os

JOKE = (
    "I spent three years watering the office plant before learning "
    "it was fake, which makes it the most productive employee here."
)


def main() -> None:
    # One sentence, 124 characters: setup (watering the plant), reveal
    # (it was fake), punchline (most productive employee here).
    assert 1 <= len(JOKE) <= 199, "joke must be 1-199 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(path)


if __name__ == "__main__":
    main()
