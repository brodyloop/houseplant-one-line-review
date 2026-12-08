#!/usr/bin/env python3
"""Write the houseplant's one-line review to /output/entry.txt."""

import os

LINE = "Two stars. Waters me like he's apologizing, then drowns me like he's making up for it. The sunlight is fine. I am not."

# The gate: entry.txt must be UTF-8 text of 1 to 199 characters, not
# only white space. Refuse to write a line that would fail it.
assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
assert LINE.strip(), "line must not be only white space"
assert "\n" not in LINE, "entry must be a single line"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
