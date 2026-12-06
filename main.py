#!/usr/bin/env python3
"""One Line, 2027.

Writes a single bold sentence predicting Bitcoin in 2027 to
/output/entry.txt. The sentence is the entire entry: one sentence,
at most 200 characters, UTF-8 text, specific and unhedged.

Run: python3 main.py
"""

import os

LINE = (
    "In 2027, Bitcoin will top $250,000 \u2014 and your bank will still charge "
    "you rent for holding your own money."
)


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry is {len(text)} characters, must be 1-200")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
