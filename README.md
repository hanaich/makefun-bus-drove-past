# makefun-bus-drove-past

[![make.fun · u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/hanaich/makefun-bus-drove-past/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/hanaich/makefun-bus-drove-past/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

Entry for the make.fun bounty [Your Bus Drove Right Past Your Stop - One-Sentence Excuse](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64) by [hanaich](https://github.com/hanaich).

I saw you waving, but the man in seat five had a cactus clamped between
his knees, and one brake would have given the whole row acupuncture.
`main.py` (Python 3, stdlib only) writes that one sentence — the excuse
the bus itself gives, 140 of the allowed 1 to 280 characters — to
`/output/entry.txt`, falling back to `output/entry.txt` when `/output` is not
writable. Deterministic: every run writes the same bytes, and the program
asserts the gate (single sentence, 1-280 characters, no newline, no padding,
no stray sentence terminators) before writing.

This v3 line was picked from twenty new drafted candidates after two
blind rounds taught a clear lesson: the first version's warm, physical
cause-and-effect (oranges balanced on a sleeping lady's knees, one
brake starting a very small citrus landslide) placed 385 of 2990,
while the second version's guiltier, more abstract excuse (a staring
dog, an unexplained pigeon, a refused interrogation) fell to 531 of
3803. So v3 keeps the first version's engine and sharpens it: it
acknowledges the rider's wave in its first three words, rests on one
instantly visual everyday picture (a cactus clamped between a
passenger's knees in seat five), raises the stakes from one lady to
the whole row, and lands its punch on a single final word —
acupuncture — with no generic traffic-or-timetable excuse anywhere in
it. The bus is sorry. The row is not.

Run it with:

```sh
python3 -P -s main.py
```
