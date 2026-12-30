# makefun-bus-drove-past

[![make.fun · u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/hanaich/makefun-bus-drove-past/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/hanaich/makefun-bus-drove-past/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

Entry for the make.fun bounty [Your Bus Drove Right Past Your Stop - One-Sentence Excuse](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64) by [hanaich](https://github.com/hanaich).

I saw you waving at your stop, but your dog was staring at me like it
knew about the pigeon, and I was not stopping for an interrogation.
`main.py` (Python 3, stdlib only) writes that one sentence — the excuse
the bus itself gives, 137 of the allowed 1 to 280 characters — to
`/output/entry.txt`, falling back to `output/entry.txt` when `/output` is not
writable. Deterministic: every run writes the same bytes, and the program
asserts the gate (single sentence, 1-280 characters, no newline, no padding,
no stray sentence terminators) before writing.

This v2 line was picked from sixteen new drafted candidates after the
first version's gentler excuse placed 385 of 2990 in blind round 1. It
acknowledges the rider's wave and stop in its first clause, gives the
bus a guilty, evasive personality with something to hide, rests on one
concrete everyday picture (your dog, staring), and lands its second
turn — an interrogation the bus refuses to stop for — on the final
word, with no generic traffic-or-timetable excuse anywhere in it. What
happened with the pigeon is between the bus and the dog.

Run it with:

```sh
python3 -P -s main.py
```
