#!/usr/bin/env python3
"""One-line excuse for being late, repair version 4.

Writes exactly one deadpan excuse line to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output).

The consequence has already happened and can be counted: eleven
plants watered fast, then half an hour spent apologising to the
one that was never alive. Efficiency first, dignity second: the
six-minute sprint makes the thirty-minute apology the real delay,
and March dates how long the narrator had been fooled.
"""

import os
import sys

ENTRY = "I watered 11 plants in 6 minutes, then spent 30 minutes apologizing to the one plastic fern I'd been watering since March."

STOCK_PHRASES = (
    "alarm didn't go off",
    "stuck in traffic",
    "dog ate",
    "overslept",
    "bus was late",
)

MIN_BYTES = 60
MAX_BYTES = 199


def entry_bytes(line):
    """Return the UTF-8 byte length of the entry line."""
    return len(line.encode("utf-8"))


def check_single_line(line):
    """The bounty wants one line: no embedded line breaks."""
    assert "\n" not in line, "entry must be a single line"
    assert "\r" not in line, "entry must be a single line"
    assert line == line.strip(), "entry must not have padding"
    return line


def check_length(line):
    """Keep the line short enough to land in one breath."""
    size = entry_bytes(line)
    assert MIN_BYTES <= size <= MAX_BYTES, size
    return size


def check_not_stock(line):
    """Reject the generic excuses everyone else submits."""
    lowered = line.lower()
    for phrase in STOCK_PHRASES:
        assert phrase not in lowered, phrase
    return line


def check_punctuation(line):
    """A deadpan excuse ends flat, with a full stop."""
    assert line.endswith((".", '."')), line[-2:]
    return line


def check_countable(line):
    """Plants and minutes are counted, not waved at."""
    digits = [char for char in line if char.isdigit()]
    assert len(digits) >= 4, "excuse needs countable details"
    return line


def validate(line):
    """Run every entry check and return the line unchanged."""
    check_single_line(line)
    check_length(line)
    check_not_stock(line)
    check_punctuation(line)
    check_countable(line)
    return line


def output_path():
    """Resolve where entry.txt belongs for this run."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def write_entry(line):
    """Write the validated line with no trailing newline."""
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return path


def main():
    line = validate(ENTRY)
    write_entry(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
