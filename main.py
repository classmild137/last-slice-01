#!/usr/bin/env python3
"""Last Slice, One Line - make.fun entry.

Writes one line, 1-140 chars, to /output/entry.txt: the voice of the last
slice of pizza left in the box that nobody took.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-140 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
"""

import os

LINE = (
    "The fridge light clicks on, somebody sighs, and I get passed over "
    "for leftover rice. I am a pizza. Rice. Let that sink in."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-140")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    print(LINE)


if __name__ == "__main__":
    main()
