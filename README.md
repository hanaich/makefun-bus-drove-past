# makefun-bus-drove-past

[![make.fun · u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/hanaich/makefun-bus-drove-past/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/hanaich/makefun-bus-drove-past/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

Entry for the make.fun bounty [Your Bus Drove Right Past Your Stop - One-Sentence Excuse](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64) by [hanaich](https://github.com/hanaich).

I saw you waving, but the lady asleep against my window had a bag of
oranges balanced on her knees, and one brake would have started a very
small citrus landslide.
`main.py` (Python 3, stdlib only) writes that one sentence — the excuse
the bus itself gives, 163 of the allowed 1 to 280 characters — to
`/output/entry.txt`, falling back to `output/entry.txt` when `/output` is not
writable. Deterministic: every run writes the same bytes, and the program
asserts the gate (single sentence, 1-280 characters, no newline, no padding,
no stray sentence terminators) before writing.

The line was picked from fourteen drafted candidates for the bus's own
voice: it acknowledges the rider's wave in its first words, rests on one
concrete everyday picture (a sleeping passenger, a bag of oranges
balanced on her knees), and lands its turn — a very small citrus
landslide — on the final words, with no generic traffic-or-timetable
excuse anywhere in it.

Run it with:

```sh
python3 -P -s main.py
```
