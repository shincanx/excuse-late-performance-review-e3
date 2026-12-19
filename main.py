#!/usr/bin/env python3
"""Performance Review — one-line excuse for being late to work.

Entry for the make.fun bounty "One Line: The Funniest Excuse for
Being Late to Work". Writes the single excuse line to entry.txt
inside $MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os
from pathlib import Path

# The joke: he was ready to leave, but the mirror demanded a formal
# workplace ritual first — punctuality defeated by his own reflection.
EXCUSE = "I left on time, but my reflection insisted on a performance review before we could go."


def resolve_output_dir() -> Path:
    """Return the grader-provided output directory, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
