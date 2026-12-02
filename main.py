#!/usr/bin/env python3
"""Drama Queen Houseplant.

Writes one line -- the most dramatic, funniest single line a houseplant
nobody has watered could say, in the plant's own voice -- to
/output/entry.txt. Pure standard library, no network, no secrets.
"""

import pathlib

DESTINATION = pathlib.Path("/output/entry.txt")

# The line, fixed: 133 characters, one sentence of wounded dignity
# (47 days without a drop) and one absurd turn at the end (the desert
# plant now waters ME out of pity).
LINE = (
    "I survived 47 days without a drop, and I want it on the record "
    "that the cactus \u2014 the actual desert plant \u2014 now waters "
    "ME out of pity."
)


def check_line(line: str) -> str:
    """Guard the line: one non-empty line, 1-140 chars, no stray spaces."""
    if not line:
        raise ValueError("entry line must not be empty")
    if line != line.strip():
        raise ValueError("entry line must have no leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line.strip() != line or not line.strip():
        raise ValueError("entry line must not be only whitespace")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")
    # The chosen line is fixed: 133 chars. Any drift means the line was
    # changed and must be re-judged before shipping.
    if len(line) != 133:
        raise ValueError(f"entry must be exactly 133 chars, got {len(line)}")
    return line


def write_entry(path: pathlib.Path, line: str) -> None:
    # Write inside /output only; never delete or recreate the directory.
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")  # no trailing newline


def main() -> None:
    line = check_line(LINE)
    write_entry(DESTINATION, line)


if __name__ == "__main__":
    main()
