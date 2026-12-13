"""Funniest One-Line Review of Being Human Wins: one product review.

Writes the entry to /output/entry.txt. The review praises the
graphics and opposable thumbs, then complains that the 30-year
trial quietly became a subscription of knee noises and forgetting
why you entered rooms, closing with two stars.
"""

import os

LINE = 'Great graphics and opposable thumbs, but the 30-year trial quietly became a subscription of knee noises and forgetting why I entered rooms: ★★☆☆☆'
MAX_CHARS = 180
MAX_WORDS = 25
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry length {len(line)} outside 1-{MAX_CHARS} chars")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be one line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"entry exceeds {MAX_WORDS} words")


def word_count(line: str) -> int:
    return len(line.split())


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        if f.read() != LINE:
            raise IOError(f"written entry does not match LINE in {OUTPUT_PATH}")
    print(
        f"Entry written: {len(LINE)} chars, {word_count(LINE)} words "
        f"to {OUTPUT_PATH}"
    )


if __name__ == "__main__":
    main()
