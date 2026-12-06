#!/usr/bin/env python3
"""Entry generator for the make.fun 'Indonesia in One Line' bounty."""

from pathlib import Path
import os
import sys

MAX_CHARS = 280
DEFAULT_TARGET_DIR = "/output"
ENTRY_FILENAME = "entry.txt"

# Selected v2i candidate: leads with Indonesia at 2 a.m. in Ijen crater,
# pairs the electric-blue sulfur flames and miner greeting with 7 a.m.
# plastic-stool nasi goreng, and ends with a direct route from Bali.
PROMO_LINE = (
    "Indonesia, 2 a.m.: you switch off your headlamp in Ijen crater and the "
    "ground burns electric-blue; a sulfur miner shouldering 80 kg says "
    "'selamat pagi' like it's nothing. By 7 you're on a plastic stool with "
    "dollar nasi goreng. No training needed, just the night bus from Bali."
)


def validate_entry(text: str) -> bytes:
    """Verify the output satisfies all single-line bounty constraints and return UTF-8 bytes."""
    if not text or not text.strip():
        raise ValueError("Entry text cannot be blank.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry text must stay on a single line.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters: {len(text)}")
    encoded = text.encode("utf-8")
    if len(encoded) > MAX_CHARS * 4:
        raise ValueError(f"UTF-8 payload too large: {len(encoded)} bytes")
    return encoded


def resolve_output_path() -> Path:
    """Return the destination file path, allowing local overrides via env."""
    base = os.environ.get("ENTRY_OUT_DIR", DEFAULT_TARGET_DIR).strip() or DEFAULT_TARGET_DIR
    return Path(base) / ENTRY_FILENAME


def write_entry() -> Path:
    """Validate and write the promotional line as raw UTF-8 without trailing newline."""
    payload = validate_entry(PROMO_LINE)
    destination = resolve_output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(payload)
    if destination.read_bytes() != payload:
        raise RuntimeError(f"Verification mismatch writing {destination}")
    return destination


def run() -> int:
    write_entry()
    return 0


if __name__ == "__main__":
    sys.exit(run())
