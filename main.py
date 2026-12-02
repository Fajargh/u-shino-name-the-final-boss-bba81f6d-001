#!/usr/bin/env python3
"""Name the Final Boss - entry program.

Writes a single original final-boss name to /output/entry.txt.

The name: "The Unraveling" - two words, fifteen characters.
A title, not a description: the last encounter is the moment the
world itself comes apart, and the boss is the thing doing the
unravelling. It is spoken as a proper name, it is easy to repeat
days later, and it hints at scale and menace without explaining
itself. It is an original title, not a blend of familiar fantasy
or sci-fi name parts.

The sealed gate requires UTF-8 text of 1 to 60 characters, not
only whitespace. This program writes exactly the name and a
trailing newline, nothing else.
"""

import os
from pathlib import Path

BOSS_NAME = "The Unraveling"

# The harness runs the program in a sandbox where /output is the
# artifact directory. OUTPUT_DIR is honoured only so the entry can
# be tested locally; the default is always /output.
DEFAULT_OUTPUT_DIR = "/output"


def output_path() -> Path:
    """Return the path of the entry file."""
    output_dir = os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return Path(output_dir) / "entry.txt"


def main() -> None:
    """Write the boss name to the entry file."""
    name = BOSS_NAME.strip()
    words = name.split()
    if not 1 <= len(words) <= 3:
        raise ValueError("boss name must be one to three words")
    if not 1 <= len(name) <= 60:
        raise ValueError("boss name must be 1 to 60 characters")

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(name + "\n", encoding="utf-8")
    print(f"Wrote {len(name)}-character entry to {path}")


if __name__ == "__main__":
    main()
