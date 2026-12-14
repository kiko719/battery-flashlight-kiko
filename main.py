#!/usr/bin/env python3
"""Phone battery at 3% one-liner for make.fun: writes one line to /output/entry.txt."""
import os
import sys

LINE = (
    "You used me as a flashlight to find the charger "
    "you left in another room. I have seen enough."
)


def validate(text):
    if not (1 <= len(text) <= 200):
        raise ValueError(f"length {len(text)} outside 1-200")
    if len(text.split()) > 25:
        raise ValueError("more than 25 words")
    if "\n" in text or "\r" in text:
        raise ValueError("must be a single line")
    if not text.isascii():
        raise ValueError("must be ASCII")
    if not text.strip() or text != text.strip() or "\t" in text:
        raise ValueError("no blank text, edge spaces, or tabs")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    out_path = "/output/entry.txt"
    with open(out_path, "w", encoding="ascii", newline="") as f:
        f.write(LINE)
    with open(out_path, "r", encoding="ascii", newline="") as f:
        back = f.read()
    if back != LINE:
        raise RuntimeError("read-back mismatch")
    validate(back)
    print(f"wrote {len(back)} chars, {len(back.split())} words to {out_path}")
    print(back)
    return 0


if __name__ == "__main__":
    sys.exit(main())
