#!/usr/bin/env python3
"""One-line Indonesian answer: is all water the same?

Writes the entry line to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
The line answers "Tidak" and gives the reason in the same breath: every
glass of water has lived a different life, so no two are the same water,
even though the molecule is identical.
"""

import os
import sys

ENTRY_LINE = (
    "Tidak. Sama-sama H2O, tapi gelas ini pernah jadi hujan, "
    "sungai, bahkan keringatmu."
)
MAX_CHARS = 140
FILENAME = "entry.txt"


def entry_path():
    """Where the answer goes: the runner's output dir, or /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    return os.path.join(base, FILENAME)


def validate(line):
    """The bounty gate: UTF-8 text, exactly one line, 1-140 chars."""
    if not line or line != line.strip():
        return "line must be non-empty with no leading/trailing space"
    if "\n" in line or "\r" in line or "\t" in line:
        return "line must be a single line with no newline or tab"
    if len(line) > MAX_CHARS:
        return "line is %d chars, over the %d cap" % (len(line), MAX_CHARS)
    line.encode("utf-8")
    return None


def publish(line):
    """Write the line plus a trailing newline; chmod only this file."""
    problem = validate(line)
    if problem:
        print("invalid entry: %s" % problem, file=sys.stderr)
        return 2
    path = entry_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != line + "\n":
            print("entry.txt did not round-trip", file=sys.stderr)
            return 3
    return 0


if __name__ == "__main__":
    sys.exit(publish(ENTRY_LINE))
