#!/usr/bin/env python3
"""Write the one-line tech roast to the competition output directory.

The roast lives beside this file in entry.txt, so the text can be revised
without touching the program. Output is a byte-for-byte copy of that file:
no newline appended, no timestamp, no randomness, so every run is identical.
"""

import os
import sys

ROAST_FILE = "entry.txt"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, ROAST_FILE), "rb") as fh:
        roast = fh.read()

    # Gate: UTF-8, 1-160 characters, not only whitespace, one line.
    line = roast.decode("utf-8")
    assert 1 <= len(line) <= 160, "length outside the gate"
    assert line.strip(), "entry is blank"
    assert "\n" not in line, "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, ROAST_FILE), "wb") as fh:
        fh.write(roast)

    sys.stderr.write("wrote %d chars to %s\n" % (len(line), out_dir))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
