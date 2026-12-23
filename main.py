#!/usr/bin/env python3
"""BreakGlassKevin: one line naming Santa's backup reindeer.

Writes the entry line to entry.txt inside the output directory
($OUTPUT_DIR, defaulting to /output). Standard library only.
"""

import os
import sys

# The whole entry: a single line, well under the 160-character cap.
# "Break glass" marks Kevin as the emergency stand-in, 1939 is the year
# Rudolph debuted, and the closing beat trusts the reader to finish it.
LINE = (
    "In case of fog, break glass: Kevin, Santa's backup reindeer "
    "since 1939 \u2014 still no song."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
