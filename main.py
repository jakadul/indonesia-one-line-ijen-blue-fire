#!/usr/bin/env python3
"""Indonesia in One Line: writes one line promoting Indonesia to /output/entry.txt."""
import os

# Why this line: one concrete scene the reader can stand in (Ijen's blue fire at
# 2 a.m.), a local voice ('selamat pagi'), and a price and time that make the trip
# feel close and possible. It won 258 of 300 local pairwise games against a random
# sample of the field and 15 of 16 against its hardest rivals.
LINE = "Headlamp off at 2 a.m. in Java's Ijen crater: the ground burns electric-blue and a sulfur miner shouldering 80 kg says 'selamat pagi' like it's nothing. By 7, nasi goreng at the trailhead, a dollar. You'll do it before breakfast; you'll talk about it for life."

# Default is /output; set ENTRY_OUT_DIR to write elsewhere (e.g. testing without root).
OUTPUT_DIR = os.environ.get("ENTRY_OUT_DIR") or "/output"


def main():
    # Gate: UTF-8 text, 1-280 characters, one line, not only whitespace.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    assert len(LINE.encode("utf-8")) <= 4 * 280, "UTF-8 byte length out of range"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # newline="" disables newline translation, so the file holds exactly LINE.
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
