"""Your Wallet's One-Line Yelp Review of Your Spending — entry v3.

Writes a single one-line Yelp-style review (<=199 chars) to /output/entry.txt.
"""

import os

LINE = (
    "One star. At 3:02 a.m., a $57 \"emergency\" purchase: a sword-shaped "
    "umbrella. It has rained zero times since. I keep the receipt like a scar."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
