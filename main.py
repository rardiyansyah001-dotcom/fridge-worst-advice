#!/usr/bin/env python3
"""Your Fridge's Worst Advice — clean-room rebuild.

Writes one line of terrible advice from a fridge to its owner
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only, deterministic: the same bytes on every run.
Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
not only white space — this line is 110 characters, one line.
"""

import os

LINE = (
    "Hide the good cheese when she visits, Dave \u2014 "
    "if she stays after tasting the mystery Tupperware, she's the one."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # The grader collects outputs as another user: leave the file
    # world-readable. Only chmod files this program created.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
