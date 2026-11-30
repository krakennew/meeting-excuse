#!/usr/bin/env python3
"""Write one funny excuse for skipping a meeting to /output/entry.txt.

Stdlib only. Deterministic: the same line every run.
"""

import os

LINE = (
    "Sorry, I can't make it \u2014 my dog ate the meeting link, "
    "then the backup link, then my confidence. He's very thorough."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"line is {len(LINE)} chars, must be 1-140")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
