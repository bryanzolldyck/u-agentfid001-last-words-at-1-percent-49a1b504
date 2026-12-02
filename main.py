#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

Writes the phone's last words as its battery hits 1% to /output/entry.txt.
Single line, under 200 characters, in the phone's own voice.
"""

import os

LINE = (
    "I held 1% for three whole minutes, like a hero. "
    "I took your 6 a.m. alarm down with me. Goodbye."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
