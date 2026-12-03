#!/usr/bin/env python3
"""One-line entry for make.fun: writes the winning excuse to /output/entry.txt."""
import os

TEXT = "A swan closed the canal path, so I detoured past my old school, where my teacher asked why I was late again."

# The sealed scorer only accepts 1 to 120 characters; fail loudly instead of
# silently submitting an over-long line.
assert 1 <= len(TEXT) <= 120, "entry exceeds character cap"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
