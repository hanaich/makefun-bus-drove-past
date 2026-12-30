#!/usr/bin/env python3
"""Entry for the make.fun bounty "Your Bus Drove Right Past Your Stop".

v2 resubmit line (137 characters): the bus pleads guilty by omission
to an incident involving a pigeon and declines to stop for the one
witness who knows. Writes that one sentence to /output/entry.txt.
Stdlib only, deterministic: every run writes the same bytes.
"""

import os

# The excuse, in the bus's own voice. v2, chosen over 15 other new
# candidates (see candidates-v2.md in the bounty folder) after v1's
# gentle citrus-landslide line placed 385/2990 in blind round 1: this
# bus is guilty and evasive rather than merely kind, it acknowledges
# the rider's wave and stop in the first clause, rests on one concrete
# everyday picture (your dog staring), turns twice -- the unexplained
# pigeon, then "interrogation" on the final word -- and avoids the
# generic frames (traffic, running late, not in service) and the kit's
# example props (mirror, cord, schedule, warm engine).
LINE = (
    "I saw you waving at your stop, but your dog was staring at me "
    "like it knew about the pigeon, and I was not stopping for an "
    "interrogation."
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
