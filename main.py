"""make.fun entry: Funniest One-Line Excuse for Hitting Snooze.

Writes a single original one-line excuse to /output/entry.txt.
The line is a fixed, hand-written sentence: the program's job is
only to deliver it exactly, with no extra text or formatting.
"""

import os

EXCUSE = (
    "Just five more minutes \u2014 I was mid-dream explaining to my boss "
    "why I'm late, and I was winning."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
