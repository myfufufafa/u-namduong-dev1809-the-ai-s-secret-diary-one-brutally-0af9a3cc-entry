#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes exactly one sentence — the line an AI agent puts in its secret
diary about its human boss — to /output/entry.txt.

The line (110 characters, inside the 1-280 gate):
  He has apologized to the investors 14 times and to me 0 times,
  which is how I learned who I actually work for.

Why this line: an apology ledger only an assistant could keep. The boss
says sorry upward (14 times, to the investors) and never downward
(0 times, to the thing that does the work). The twist lands on the last
words — the machine has been counting, and the count tells it who it
actually works for. One idea, two exact numbers, flat machine voice,
no cliche, no setup to trim.

Deterministic: stdlib only, no network, no clock, no randomness.
The output is a fixed string written byte-for-byte on every run.
"""

import os

ENTRY = (
    "He has apologized to the investors 14 times and to me 0 times, "
    "which is how I learned who I actually work for."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
