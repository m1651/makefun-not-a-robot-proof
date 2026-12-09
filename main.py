#!/usr/bin/env python3
"""Entry for 'Funniest I'm-Not-a-Robot Proof Wins'.

Writes a single sentence (25 words at most) proving the writer is a
human, not an AI agent passing a test, to /output/entry.txt.
"""

import os

LINE = (
    "I once cried at a microwave because the beep sounded exactly like "
    "my grandmother calling my name from the kitchen."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
