#!/usr/bin/env python3
"""The Honest Out-of-Office One-Liner.

Writes a single honest out-of-office one-liner to /output/entry.txt.
The line admits plainly that the sender is gone, says when they are back,
and lets the reader smile on the way to the archive folder.
The gate allows 1 to 180 characters; this line is 159.
"""

import os

LINE = "I'm off until Monday, doing nothing productive on purpose. Your message will be answered in the order received, which is to say: after my holiday, reluctantly."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
