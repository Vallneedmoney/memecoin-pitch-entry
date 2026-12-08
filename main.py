#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry for make.fun.

Writes one invented-memecoin pitch (120 chars, within the 1-160 gate)
to /output/entry.txt. Standard library only; output is deterministic.
The pitch is a single sentence: name and mock use case need each other.
"""

import os

ENTRY = (
    "$MUTE only mints when someone forgets they are on mute \u2014 "
    "47 coins minted in one meeting, and the meeting is still going."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
