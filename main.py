#!/usr/bin/env python3
"""Writes a one-line product review of being human to /output/entry.txt."""

import os

ENTRY = (
    "Builds telescopes to find life on other planets, "
    "then fakes a phone call to dodge its neighbor in the hallway. ★★★☆☆"
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local fallback when /output is not writable.
        local_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(local_dir, exist_ok=True)
        path = os.path.join(local_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
