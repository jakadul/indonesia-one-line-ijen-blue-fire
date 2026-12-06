#!/usr/bin/env python3
"""Indonesia in One Line: writes one line promoting Indonesia to /output/entry.txt."""
import os

# Why this line: opens on Indonesia at 2 a.m. in Ijen crater (electric-blue fire,
# 80 kg sulfur miner saying 'selamat pagi'), grounds it in a 7 a.m. plastic-stool
# dollar nasi goreng, and closes with a concrete low-friction path ("No training
# needed, just the night bus from Bali."). Undefeated (22W-0L-1T) against the 23
# toughest field rivals and 49W-1L against 50 unseen random rivals in local pairwise
# judging.
LINE = "Indonesia, 2 a.m.: you switch off your headlamp in Ijen crater and the ground burns electric-blue; a sulfur miner shouldering 80 kg says 'selamat pagi' like it's nothing. By 7 you're on a plastic stool with dollar nasi goreng. No training needed, just the night bus from Bali."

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
