#!/usr/bin/env python3
"""Your Fridge's Worst Advice — v3 (restores the v1 matchmaker line).

Writes exactly one line of terrible fridge advice to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""
import os

LINE = "Hide the good cheese when she visits, Dave — if she stays after tasting the mystery Tupperware, she's the one."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod(path, 0o644)
