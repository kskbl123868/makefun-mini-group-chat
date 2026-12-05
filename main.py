#!/usr/bin/env python3
"""Write this entry's group chat name to /output/entry.txt.

The entry text lives in entry.txt next to this file; this program reads it
and reproduces it byte for byte as the competition's artifact.
"""

import os

ENTRY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
OUTPUT_FILE = "/output/entry.txt"


def main():
    with open(ENTRY_FILE, "rb") as f:
        text = f.read()
    # The gate accepts UTF-8 text of 1 to 140 characters, not only
    # whitespace; refuse to write anything that would fail it.
    decoded = text.decode("utf-8")
    if not 1 <= len(decoded) <= 140 or not decoded.strip():
        raise ValueError("entry must be 1-140 non-blank characters")
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "wb") as f:
        f.write(text)
    print(decoded)


if __name__ == "__main__":
    main()
