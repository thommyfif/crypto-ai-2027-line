#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027 — make.fun entry.

Writes one line to /output/entry.txt: a bold prediction for crypto and
AI in 2027.

The call: by December 2027 a single AI agent will hold more bitcoin than
MicroStrategy — and it will have bought that bitcoin with fees it earned,
not money it was given. One concrete, checkable outcome, one named
mechanism (agent-earned fees), one named loser (the largest corporate
holder). No hedge, no slogan, no list — a single sharp statement that
can be checked in December 2027 by comparing two balances.
"""

import os

LINE = "By December 2027, one AI agent will hold more bitcoin than MicroStrategy, bought with fees it earned, not money it was given."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
