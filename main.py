#!/usr/bin/env python3
"""The Self-Checkout Is Judging You — make.fun entry.

Writes one funny line in the voice of a smug self-checkout machine
to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
"""

import os

ENTRY = (
    "Four energy drinks, one banana, zero plan. "
    "Please place your life choices in the bagging area "
    "\u2014 even the banana is judging you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
