#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun bounty entry.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026,
a definite number plus one sentence of reasoning, to /output/entry.txt.
The program takes no input, fetches no data and makes no network calls:
the call is fixed at build time from the market context of 6 December 2026.
"""

import os
import sys


# Gate from the bounty brief: the call must fit in one line of <= 280 chars.
MAX_CHARS = 280

ENTRY = (
    "Bitcoin: $41,800 at 00:00 UTC on 8 December 2026, because a 28% "
    "seven-day liquidation cascade that printed a $42,000 low on Dec 4 "
    "keeps bleeding as forced sellers push through that low toward the "
    "$40,000 round-number magnet."
)


def validate_entry(text: str) -> None:
    """Self-check: the call must be one non-empty line within the gate."""
    assert text, "entry line must not be empty"
    assert "\n" not in text, "entry line must be a single line"
    assert len(text) <= MAX_CHARS, (
        f"entry line is {len(text)} chars, over the {MAX_CHARS}-char gate"
    )
    assert text.startswith("Bitcoin: $"), "entry line must open with the call"


def write_entry(text: str, out_dir: str) -> str:
    """Write the validated entry line to entry.txt, no trailing newline."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(ENTRY, out_dir)
    sys.stdout.write(ENTRY + "\n")
    sys.stderr.write(f"wrote {len(ENTRY)} chars to {path}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
