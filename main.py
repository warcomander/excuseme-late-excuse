#!/usr/bin/env python3
"""ExcuseMe: writes the entry text to /output/entry.txt.

One line, 149 characters: an App Store style description of a late-excuse
app that carries the excuse itself inside the listing copy.
"""

import os

ENTRY = "ExcuseMe auto-texts your boss a late excuse in 2 taps — 47 pre-loaded disasters, today's: 'trapped in elevator with 3 clowns & a mime.' Download now."


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
