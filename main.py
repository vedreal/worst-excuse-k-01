#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

make.fun bounty entry. Writes one funny one-line excuse to
/output/entry.txt and validates the competition gate before writing:
the entry must be UTF-8 text of 1 to 280 characters, not only white
space, and it must land as a single line.

The chosen line (127 characters) was picked from seven candidates,
each scored in writing against every judge criterion in
candidates.md. The winner: a cat walks across the keyboard mid-reply
and the letter k turns out to be the most dignified thing she wrote.
It is specific (a named culprit, a concrete action), vivid (anyone can
picture the cat strolling over the keys), and the punchline twists at
the very last words.
"""

import os
import sys

LINE = (
    "I was typing a heartfelt reply when my cat walked across the "
    "keyboard, and honestly 'k' was the most dignified thing she wrote."
)

MIN_CHARS = 1
MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Check the line against the competition gate (1-280 chars)."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(line))
        )
    if "'k'" not in line:
        raise ValueError("entry must be an excuse for the 'k' reply")
    line.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print("wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
