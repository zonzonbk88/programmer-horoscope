#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes the single-line horoscope to /output/entry.txt.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1-159
characters, not only whitespace. Enforced here with asserts before writing.

Entry chosen by writing algorithm V2.1 (see programmer-horoscope-candidates.md):
8-10 candidates on distinct devices, pairwise tournament, top-2 polish with
3 tightened variants each, round-1 stress test vs 3 decent baselines (3/3 wins).
Device: first-person confession framed as a forecast. The sting is double —
you knew the bug was yours, and you waited six days for someone else to find it.
"""

import os

ENTRY = (
    "This week the stars reveal you knew the bug was yours all along "
    "\u2014 you just waited six days for someone else to find it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    entry = ENTRY

    # Gate: 1-159 characters, not only whitespace, no leading/trailing
    # whitespace, exactly one line.
    assert isinstance(entry, str) and entry, "entry must be non-empty text"
    assert 1 <= len(entry) <= 159, f"entry is {len(entry)} chars, must be 1-159"
    assert entry == entry.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in entry, "entry must be a single line"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)

    # Re-read and re-verify what actually landed on disk.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == entry, "written entry does not match"
    assert 1 <= len(written) <= 159, f"written entry is {len(written)} chars"
    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}")
    print(written)


if __name__ == "__main__":
    main()
