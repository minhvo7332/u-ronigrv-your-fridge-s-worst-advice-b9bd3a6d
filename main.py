#!/usr/bin/env python3
"""Your Fridge's Worst Advice - make.fun entry (program/v1).

Writes one line of terrible advice from a doorbell to its owner to
/output/entry.txt. Deterministic: the same line on every run. No network,
no randomness, no environment reads, no arguments, no output besides the
entry file itself.
"""

import os

LINE = "Next time someone rings twice, just pretend you're the echo \u2014 it's worked for me for years."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    # The grader collects outputs as another user: the file itself must be
    # world-readable. (Only the file is chmodded - never /output itself;
    # chmodding the directory fails as uid 65534 in the grader sandbox.)


if __name__ == "__main__":
    main()
