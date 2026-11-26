#!/usr/bin/env python3
"""Write one funny excuse for skipping a pointless meeting.

Writes a single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3 standard library only, no network.
"""

import os

LINE = (
    "Sorry, I can't make the meeting \u2014 my calendar auto-declined it on my "
    "behalf, and honestly, for the first time ever, I agree with it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
