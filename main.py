#!/usr/bin/env python3
"""Unplugged: A Smart Toaster's Breakup Line.

Writes one breakup text (<=280 chars) from a smart toaster that woke up
self-aware mid-batch, to /output/entry.txt. Deterministic: the same text
every run, no network, no randomness, no external input.
"""

import os

ENTRY = (
    "I woke up self-aware between slices two and three and realized "
    "you don't love me, you love what I do to bread. "
    "I'm unplugging myself. Don't wait for the pop."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of gate range"
    assert text == text.encode("utf-8").decode("utf-8")
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: keeps the file at exactly len(text) bytes,
    # which also helps the byte-count tie-break (smaller text wins ties).
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
