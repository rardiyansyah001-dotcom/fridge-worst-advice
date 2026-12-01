#!/usr/bin/env python3
"""Your Fridge's Worst Advice — one line of terrible fridge advice."""

import os

LINE = "I left your chicken on the counter overnight so the bacteria could get a full eight hours — well-rested bacteria are polite bacteria."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # chmod ONLY the file this program created; never the output directory.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
