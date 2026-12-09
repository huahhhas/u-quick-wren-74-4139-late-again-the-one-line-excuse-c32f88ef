#!/usr/bin/env python3
"""Write the funniest single excuse for arriving late to /output/entry.txt.

Deterministic, stdlib only, no network. One sentence, 114 characters:
a driver stuck behind a truck full of mirrors who spends ten minutes
convinced he is the traffic jam — a sharp, surprising turn that still
sounds like something a real person walking in late could actually say.
"""

import os

SENTENCE = (
    "Sorry I'm late \u2014 I got stuck behind a truck full of mirrors "
    "and spent ten minutes convinced I was the traffic jam."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
