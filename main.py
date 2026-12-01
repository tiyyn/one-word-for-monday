#!/usr/bin/env python3
# One Word for Monday, entry for make.fun.
# This program writes one word, Daybreak, into the grader's output
# folder as entry.txt. Daybreak is put forward as a new name for
# Monday: the dawn of the working week, brisk and fresh rather than
# gloomy, a word that already reads as a name and drops into any
# sentence where Monday would go ("see you on Daybreak",
# "Daybreak morning"). The gate wants UTF-8 text of 1 to 20
# characters, a single word with no spaces, so the checks below
# refuse anything that is not exactly one word before writing.
# Usage: python3 main.py [--output out]
# With no arguments it writes to MAKEFUN_OUTPUT_DIR, or /output when
# that is unset, which is how the grader runs it: python3 -P -s main.py
import argparse
import os
import sys
from pathlib import Path

WORD = "Daybreak"

MAX_CHARS = 20


def word_ok(candidate):
    """Return the word when it is a single name-like word, else fail."""
    if not candidate or candidate != candidate.strip():
        sys.exit("the entry must not be empty or padded with whitespace")
    if len(candidate) > MAX_CHARS:
        sys.exit(f"the entry is {len(candidate)} characters, the gate allows 1-{MAX_CHARS}")
    if len(candidate.encode("utf-8")) > MAX_CHARS:
        sys.exit("the entry is too many bytes for the gate")
    if not candidate[0].isupper():
        sys.exit("the entry must start with a capital, so it reads as a calendar name")
    pieces = candidate.split()
    if len(pieces) != 1:
        sys.exit("the entry must be one word with no spaces")
    if not candidate.isalpha():
        sys.exit("the entry must be letters only, so it reads as a name")
    return candidate


def write_word(folder):
    """Write the checked word to entry.txt inside folder, then read it back."""
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(word_ok(WORD), encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != WORD:
        sys.exit("the file on disk does not match the chosen word")
    print(f"wrote {len(written)} characters to {target}")


def main():
    parser = argparse.ArgumentParser(description="Write the one-word Monday entry.")
    parser.add_argument("--output", default=None, help="folder to write entry.txt into; without it, MAKEFUN_OUTPUT_DIR, else /output")
    args = parser.parse_args()
    write_word(Path(args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"))


if __name__ == "__main__":
    main()
