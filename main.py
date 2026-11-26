#!/usr/bin/env python3
"""Self-checkout judging machine: writes one judgmental line to /output/entry.txt."""

import os
import sys

LINE = "You bought kale, a family pizza, and a single candle \u2014 I know exactly which one is the lie."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate_line(line):
    """Check the line is a non-blank UTF-8 string of 1-200 chars. Returns the stripped line."""
    line = line.strip()
    if not line:
        raise ValueError("line is blank")
    if len(line) > 200:
        raise ValueError(f"line is {len(line)} chars, over the 200-char limit")
    line.encode("utf-8")  # must be valid UTF-8
    return line


def write_entry(line, path):
    """Write the validated line to path, creating parent dirs as needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main():
    try:
        line = validate_line(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    write_entry(line, OUTPUT_PATH)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
