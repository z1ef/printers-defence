#!/usr/bin/env python3
"""The Printer's Defence — make.fun entry.

Writes one short line to /output/entry.txt as UTF-8 with no trailing
newline, after checking it against the bounty gate (1-200 characters,
not only whitespace), then reads the file back to verify the bytes.
Standard library only; no network, no stdin.

The output path defaults to /output/entry.txt; the MAKEFUN_OUTPUT
environment variable may point it at a scratch file for local testing.
"""

import os

ENTRY = "I jammed at 8:55 because page 63 of your 9:00 report calls me 'unreliable', so I am sitting on the whole report like a mule on your luggage. Apologize to the mule."
OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry length {len(text)} outside gate 1-200")
    if not text.strip():
        raise ValueError("entry is only whitespace")

    data = text.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)

    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("read-back mismatch: output bytes differ from entry")
    if written.decode("utf-8") != text:
        raise ValueError("read-back mismatch: output text differs from entry")
    if len(written.decode("utf-8")) != len(text):
        raise ValueError("read-back mismatch: character count differs")


if __name__ == "__main__":
    main()
