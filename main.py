#!/usr/bin/env python3
"""Drama Queen Houseplant — entry generator.

Writes the houseplant's one-line complaint to /output/entry.txt.
The line must be a single line of 1-140 characters, UTF-8, with no
leading or trailing whitespace and no trailing newline.
"""

import sys

LINE = "I survived 47 days without a drop, and I want it on the record that the cactus \u2014 the actual desert plant \u2014 now waters ME out of pity."

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(line) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    line.encode("utf-8")


def main(argv=None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args == ["--check"]:
        validate(LINE)
        print(f"OK: {len(LINE)} chars, {len(LINE.encode('utf-8'))} bytes, single line")
        return 0
    if args:
        print(f"usage: {sys.argv[0]} [--check]", file=sys.stderr)
        return 2
    validate(LINE)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
