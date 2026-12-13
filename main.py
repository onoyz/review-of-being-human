"""Being human, reviewed like a shipped product.

Praise first: the graphics, the opposable thumbs. Then the catch:
a thirty-year trial that quietly turned into a subscription of
knee noises and walking into rooms for forgotten reasons.
"""

from pathlib import Path

REVIEW = (
    "Great graphics and opposable thumbs, but the 30-year trial "
    "quietly became a subscription of knee noises and forgetting "
    "why I entered rooms: ★★☆☆☆"
)
MAXIMUM = 180
WORD_CAP = 25
OUTFILE = Path("/output/entry.txt")


def screen(text):
    """Enforce the sentence, word and character limits."""
    if not text.strip():
        raise ValueError("review is blank")
    if len(text) > MAXIMUM:
        raise ValueError(f"review runs {len(text)} chars, maximum {MAXIMUM}")
    if len(text.split()) > WORD_CAP:
        raise ValueError(f"review exceeds {WORD_CAP} words")
    if text.strip() != text:
        raise ValueError("review is padded at an edge")
    if any(ch in text for ch in "\n\r\t"):
        raise ValueError("review must be one line")


def publish():
    screen(REVIEW)
    OUTFILE.parent.mkdir(parents=True, exist_ok=True)
    OUTFILE.write_text(REVIEW, encoding="utf-8")
    if OUTFILE.read_text(encoding="utf-8") != REVIEW:
        raise OSError("published review differs from the source")
    spare = MAXIMUM - len(REVIEW)
    print(f"human review stored: {len(REVIEW)} chars, {len(REVIEW.split())} words, {spare} spare")


if __name__ == "__main__":
    publish()
