#!/usr/bin/env python3
"""One Word for Monday — make.fun entry.

Monday's replacement, and nothing else: Startday. The first day of the
working week, renamed for what it actually is — the day the week starts.
A real name for a calendar, brisk rather than gloomy: "See you on
Startday", "Startday morning", "the Startday blues". It is one word, no
spaces, easy to say once and remember, and it slides into every sentence
where Monday would go. Pure standard library, deterministic, no network
and no randomness: it writes the word to entry.txt inside the grader's
output directory and exits.
"""

import os
import sys

WORD = "Startday"
MAX_CHARS = 20


def check_word(word):
    """Refuse anything the gate would refuse, before writing it out.

    The gate takes UTF-8 text of 1 to 20 characters, not only whitespace.
    """
    if not isinstance(word, str) or not word:
        raise ValueError("entry word must be a non-empty string")
    if word != word.strip() or len(word.split()) != 1:
        raise ValueError("entry must be exactly one word, no whitespace")
    if len(word) > MAX_CHARS:
        raise ValueError("entry word exceeds the 20-character gate")
    if not word.isprintable():
        raise ValueError("entry word must be printable text")
    return word


def output_path():
    """Where the entry goes: the grader's output dir, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main():
    word = check_word(WORD)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(word)
    return 0


if __name__ == "__main__":
    sys.exit(main())
