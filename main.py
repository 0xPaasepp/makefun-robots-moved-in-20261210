#!/usr/bin/env python3
"""The Robots Moved In — writes one line to entry.txt.

The line, one joke about robots quietly taking over everyday life:
the robot vacuum mapped the flat and now emails a weekly crumb
report, with charts. One specific gadget, one fresh twist, lands
on first read. Pure stdlib, no input, deterministic.
"""

import os

LINE = (
    "My robot vacuum mapped my flat and now emails me "
    "a weekly crumb report \u2014 with charts."
)

OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)


def main() -> None:
    text = LINE.strip()
    # Gate check, same as the scorer's: 1-200 characters, not only whitespace.
    # (This competition's gate allows 1-240; staying within 200 satisfies both.)
    if not 1 <= len(text) <= 200:
        raise ValueError("line must be 1 to 200 characters, got %d" % len(text))
    if not text:
        raise ValueError("line must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line, no line breaks allowed")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise ValueError("written entry does not match the line")
    print("wrote %d chars to %s" % (len(text), OUTPUT_PATH))


if __name__ == "__main__":
    main()
