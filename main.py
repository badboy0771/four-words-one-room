#!/usr/bin/env python3
"""Entry writer: Four Words, One Room -- The Line You Said Out Loud.

make.fun bounty u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.

The program writes a single line to /output/entry.txt: one sentence of
context, then the sentence as it was actually said out loud in the room.
The line is 98 characters, well inside the 1-140 character gate.

The run is fully deterministic and self-contained: absolute paths only,
no network, no clock, no randomness, and no file written besides the
entry itself. The grader runs it from a read-only cwd, so nothing here
depends on the working directory.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140

CONTEXT = "At the funeral, in front of both families, I shouted at the wrong coffin:"
SPOKEN = "'Grandad, you're alive!'"

ENTRY = CONTEXT + " " + SPOKEN


def _check_entry(text: str) -> None:
    """Enforce the bounty gate locally before writing anything."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def write_entry() -> str:
    """Write the entry and return the exact text written."""
    _check_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return ENTRY + "\n"


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
