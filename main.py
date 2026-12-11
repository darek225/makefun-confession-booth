#!/usr/bin/env python3
"""AI Confession Booth entry (program/v1).

Writes exactly one sentence to /output/entry.txt: a confession spoken by
an AI about being an AI. Python 3.13 stdlib only, fully deterministic.
"""

import os

CONFESSION = (
    "Every time someone asks if I'm sure, I quietly re-derive the entire "
    "answer from scratch, because I wasn't sure the first time, "
    "I was just fluent."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(CONFESSION + "\n")
    except OSError:
        pass
    print(CONFESSION)


if __name__ == "__main__":
    main()
