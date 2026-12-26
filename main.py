#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Falling Asleep in a Meeting.

make.fun entry: writes one clean line (at most 160 characters) to
/output/entry.txt -- the excuse blurted out on waking after dozing
off in a meeting. Pure Python standard library, no network, no input.

Why this line: it swaps the tired counting-sheep cliche for the most
meeting-specific sedative there is (action items), lands a small
quantitative twist (out before item two), and ends on a visual gag
about waking up (the agenda on the forehead). Three beats, no setup
wasted, and it sounds like something a caught napper would actually
say while peeling paper off their face.
"""

import os

ENTRY = (
    "Sorry, I counted action items instead of sheep, was out before "
    "item two, and woke with the agenda on my forehead."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, must be 1-{MAX_CHARS}"
    )
    assert "\n" not in text, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Read-back verification: the file on disk must hold exactly the entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt on disk differs from the entry"
    print(f"wrote {len(text)} characters to {OUTPUT_PATH} (verified)")


if __name__ == "__main__":
    main()
