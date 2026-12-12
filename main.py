"""Writes the one-line 'your session has expired' notice to /output/entry.txt.

The bounty gate accepts UTF-8 text of 1 to 199 characters, so the line is
checked against that cap before writing, and the write is atomic (temp file
plus rename) so a partial file can never be judged.
"""

import os

LINE = (
    "Session expired. Please log in again \u2014 we remember your clicks, "
    "your cart, and your 3 a.m. habits; you're the only thing we forgot."
)

MAX_CHARS = 199


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} characters, cap is {MAX_CHARS}")
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
