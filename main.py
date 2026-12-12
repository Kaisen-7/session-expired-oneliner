"""Writes the one-line 'your session has expired' notice to /output/entry.txt."""

import os

LINE = (
    "Session expired. Please log in again \u2014 we remember your clicks, "
    "your cart, and your 3 a.m. habits; you're the only thing we forgot."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
