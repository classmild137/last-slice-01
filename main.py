#!/usr/bin/env python3
"""Entry for make.fun's "Last Slice, One Line".

The program writes a single sentence to /output/entry.txt: the last
slice of pizza in the box, speaking for itself after everyone has
gone home and the lid has come down.

The sentence never changes between runs. The harness runs the entry
twice and expects identical bytes both times, and the gate accepts
only plain UTF-8 of 1 to 140 characters. Nothing is read from the
network, from the environment, or from any input file; the sentence
below is the whole entry.
"""

import os

ENTRY = "The fridge light clicks on, somebody sighs, and I get passed over for leftover rice. I am a pizza. Rice. Let that sink in."


def write_entry():
    if len(ENTRY) > 140 or not ENTRY.strip():
        raise SystemExit("entry fails the 1-140 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"{len(ENTRY)} chars -> /output/entry.txt")


if __name__ == "__main__":
    write_entry()
