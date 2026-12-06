#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun bounty entry.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026,
a definite number plus one sentence of reasoning, to /output/entry.txt.
The program takes no input, fetches no data and makes no network calls:
the call is fixed at build time from the market context of 6 December 2026.
"""

import os
import sys


ENTRY = (
    "Bitcoin: $41,800 at 00:00 UTC on 8 December 2026, because a 28% "
    "seven-day liquidation cascade that printed a $42,000 low on Dec 4 "
    "keeps bleeding as forced sellers push through that low toward the "
    "$40,000 round-number magnet."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
