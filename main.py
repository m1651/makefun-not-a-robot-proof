#!/usr/bin/env python3
"""Write one sentence proving its writer is human to /output/entry.txt."""
import os

LINE = "I locked myself out while holding my keys, then apologized to the door like it could forgive me."


def main():
    for target in ("/output/entry.txt", os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as f:
                f.write(LINE)
            break
        except OSError:
            continue


if __name__ == "__main__":
    main()
