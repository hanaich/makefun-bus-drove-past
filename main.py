#!/usr/bin/env python3
"""Entry for the make.fun bounty "Your Bus Drove Right Past Your Stop".

v3 final line (140 characters): the bus declines to brake because a
passenger has a cactus clamped between his knees and the whole row
would pay for it. Writes that one sentence to /output/entry.txt.
Stdlib only, deterministic: every run writes the same bytes.
"""

import os

# The excuse, in the bus's own voice. v3, chosen over 19 other new
# candidates (see candidates-v3.md in the bounty folder). Board
# lesson: v1's warm physical cause-and-effect (oranges balanced on a
# sleeping lady's knees, one brake starting a citrus landslide,
# 385/2990, score 620856) beat v2's abstract guilty bus (dog, pigeon,
# "interrogation", 531/3803, score 582769), so v3 keeps v1's engine
# and sharpens it: one instantly visual everyday picture (a cactus
# clamped between a passenger's knees in seat five), higher stakes
# (the whole row, not one lady), a shorter setup, and the punch on a
# single final word, "acupuncture", that is literal and surprising
# at once. It acknowledges the wave in the first three words and
# avoids the generic frames (traffic, running late, not in service)
# and the kit's example props (mirror, cord, schedule, warm engine).
LINE = (
    "I saw you waving, but the man in seat five had a cactus clamped "
    "between his knees, and one brake would have given the whole row "
    "acupuncture."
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
