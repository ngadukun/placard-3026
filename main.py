"""Placard from 3026: explain a 2026 household object to future archaeologists.

Writes one single deadpan museum-placard line to entry.txt.
"""

import os
import sys

LINE = (
    "Exhibit 3026: the rice cooker \u2014 a humble pot that clicked once, "
    "and the whole household believed dinner was handled."
)

MAX_CHARS = 140


def main():
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        sys.exit("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        sys.exit("entry exceeds 140 characters: %d" % len(line))
    if not line:
        sys.exit("entry must not be empty")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    else:
        base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(base, exist_ok=True)
        path = os.path.join(base, "entry.txt")

    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
