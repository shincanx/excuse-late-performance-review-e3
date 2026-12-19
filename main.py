#!/usr/bin/env python3
"""Performance Review — one-line excuse for being late to work.

Entry for the make.fun bounty "One Line: The Funniest Excuse for
Being Late to Work". Writes the single excuse line to entry.txt
inside $MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

# The joke: he was ready to leave, but the mirror demanded a formal
# workplace ritual first — punctuality defeated by his own reflection.
EXCUSE = "I left on time, but my reflection insisted on a performance review before we could go."


def main() -> None:
    try:
        entry_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
        os.makedirs(os.environ["MAKEFUN_OUTPUT_DIR"], exist_ok=True)
    except KeyError:
        entry_path = "/output/entry.txt"
        os.makedirs("/output", exist_ok=True)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
