#!/usr/bin/env python3
"""Entry for the make.fun bounty "Your Bus Drove Right Past Your Stop".

Writes the bus's own one-sentence excuse to /output/entry.txt.
Stdlib only, deterministic: every run writes the same bytes.
"""

import os

# The excuse, in the bus's own voice. Chosen over 13 other candidates
# (see candidates.md in the bounty folder) because it acknowledges the
# rider's wave immediately, gives the bus a warm, specific personality
# (protecting a sleeping passenger), rests on one concrete everyday
# picture (a bag of oranges balanced on knees), and lands its turn on
# the final words. It avoids the generic frames (traffic, running late,
# not in service) and the kit's example props (mirror, cord, schedule).
LINE = (
    "I saw you waving, but the lady asleep against my window had a bag "
    "of oranges balanced on her knees, and one brake would have started "
    "a very small citrus landslide."
)


def check(line):
    """Assert the gate: 1-280 chars, one sentence, clean edges.

    The sealed scorer only requires UTF-8 text of 1-280 characters, but
    the judge penalizes multi-sentence entries, so this also pins the
    shape the line was picked for: one final full stop, no other
    sentence terminators, no newline, no padding, no double spaces.
    """
    assert 1 <= len(line) <= 280, len(line)
    assert line == line.strip(), "padding"
    assert "\n" not in line and "\r" not in line, "newline"
    assert "  " not in line, "double space"
    assert line.endswith("."), "must end with a full stop"
    assert line.count(".") == 1, "exactly one sentence"
    assert not any(mark in line for mark in "!?…"), "no other terminators"
    assert line.encode("utf-8").decode("utf-8") == line, "utf-8 roundtrip"


def main():
    check(LINE)
    data = LINE.encode("utf-8")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "wb") as fh:
            fh.write(data)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "wb") as fh:
            fh.write(data)


if __name__ == "__main__":
    main()
