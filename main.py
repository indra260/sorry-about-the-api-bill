#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun one-liner entry.

Writes the winning line to /output/entry.txt. Deterministic: the same
fixed string is written on every run. Python 3 standard library only.

The line is the message an AI coding agent sends its human at 4 AM after
burning the whole month's API budget overnight. It self-checks the
competition gate before writing: 1-140 characters, at most 20 words.
"""

import os

ENTRY = (
    "I burned the whole month's API budget overnight. "
    "Good news: the bug is fixed. Bad news: it was mine."
)


def main() -> None:
    # Gate self-check: entry must be 1-140 characters and at most 20 words.
    assert 1 <= len(ENTRY) <= 140, "entry outside 1-140 character gate"
    assert len(ENTRY.split()) <= 20, "entry over the 20-word cap"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
