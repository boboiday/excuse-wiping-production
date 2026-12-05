#!/usr/bin/env python3
"""Write the excuse line for the make.fun bounty to /output/entry.txt."""

import os

ENTRY = "Wait — that DROP DATABASE was on prod? I thought staging had the same red banner… it does not. The replica just went quiet."

OUTPUT_PATH = "/output/entry.txt"


def main():
    line = ENTRY + "\n"
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)


if __name__ == "__main__":
    main()
