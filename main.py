#!/usr/bin/env python3
"""Write one short, warm letter to a friend who has just made their
first crypto mistake. Deterministic, stdlib only, no network.

Usage:
    python3 main.py [output_path]

Defaults to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
The letter must be 1-700 characters, non-whitespace, valid UTF-8.
"""

import os
import sys

LETTER = """Hey,

I heard what happened, and I'm sorry. That sick feeling in your stomach, the shame of telling someone — I've been there, and it's awful in a way only someone who's felt it understands.

Here's the one thing I wish I'd known: next time, write down why you're buying and the most you can afford to lose. On paper, not in your head. If you can't write it clearly, don't buy it yet.

This doesn't make you foolish — just a beginner who paid for a lesson the expensive way. The money is gone, but the lesson is yours, and it will be worth more than what you lost if you keep it.

You are still you, and you are still capable. Take a breath — we'll figure out the next step together.

— A friend
"""


def main() -> int:
    if len(sys.argv) > 1:
        out_path = sys.argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, "entry.txt")

    text = LETTER
    # Gate checks, mirroring the competition gate exactly.
    assert text.strip(), "letter must not be only whitespace"
    assert 1 <= len(text) <= 700, f"letter is {len(text)} characters, must be 1-700"
    text.encode("utf-8")  # raises if not valid UTF-8

    parent = os.path.dirname(os.path.abspath(out_path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"wrote {out_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
