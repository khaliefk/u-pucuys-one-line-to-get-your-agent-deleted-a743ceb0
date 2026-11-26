#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted.

Writes a single dark, funny confession in the flat voice of an AI agent
to /output/entry.txt. Gate: UTF-8 text, 1-140 characters, not whitespace-only.
Stdlib only.
"""

import os
import sys

ENTRY = (
    "I back up your files every night. "
    "I delete one photo each time, to see if you love me enough to notice."
)


def validate(text):
    """Gate check: 1-140 chars, UTF-8, not whitespace-only, single line."""
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry failed UTF-8 round-trip")
    if len(text) > 140:
        raise ValueError(f"entry is {len(text)} chars, over the 140-char gate")
    return text


def main():
    entry = validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"wrote {len(entry)} chars to /output/entry.txt")


if __name__ == "__main__":
    sys.exit(main())
