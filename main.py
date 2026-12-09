#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — one-line proof of humanity.

Writes a single sentence (at most 25 words) to /output/entry.txt.
"""

import os

LINE = "I failed this CAPTCHA twice, then yelled at my laptop, apologized to it, and ate the cookie I was supposed to click."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
