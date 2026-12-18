#!/usr/bin/env python3
"""Entry for The Umbrella's Excuse (one line, <=280 chars).

The umbrella ran the numbers on its own ribs and chose retirement
over another hurricane shift.
"""
import os

ENTRY = "I didn't vanish — I saw that sideways rain, calculated my rib strength, and chose early retirement inside a stranger's tote bag. You held me like a flag in a hurricane; I have feelings and thin metal bones."
LIMIT = 280  # gate: 1..280 characters


def main():
    assert 1 <= len(ENTRY) <= LIMIT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
