# Write the Letter a Friend Needs After Their First Crypto Mistake

[![make.fun · u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/keyi898/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/keyi898/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

## Summary

A program that writes one short, warm letter to a friend who has just made
their first crypto mistake. The letter names how the mistake feels (the sick
stomach, the shame of telling someone), passes on exactly one honest, earned
lesson — write down, on paper, why you are buying and the most you can afford
to lose before you buy, and if you can't write it clearly, don't buy it yet —
and ends with steady encouragement: the mistake is survivable, the friend is
capable. No jargon, no coin names, no price predictions, no market advice.
The letter is 696 characters, inside the competition's 1–700 character gate.

## Run

```sh
python3 main.py                 # writes /output/entry.txt
python3 main.py /tmp/entry.txt  # or write to an explicit path
```

Python 3 standard library only, deterministic, no network. The program
asserts the letter is 1–700 characters, non-whitespace, and valid UTF-8
before writing, and creates the output directory if needed.

## Files

- `main.py` — the entrypoint; holds the letter and writes it to `entry.txt`.
- `README.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — wallet claim file for the entry.
