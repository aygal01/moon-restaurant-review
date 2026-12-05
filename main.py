"""One-Sentence Moon Restaurant Review.

Writes a single-sentence restaurant review of the Moon to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: the same sentence on
every run, stdlib only, no network.
"""

import os

REVIEW = (
    "Four stars: the tasting menu drifts across the table in the low "
    "gravity, the Earthrise view is worth the three-year waitlist, but "
    "the bill itemises oxygen by the breath \u2014 and the waiter charged "
    "me corkage for the air I brought myself."
)

MAX_CHARS = 240


def validate(text):
    """Enforce the competition gate: 1-240 chars, one line, not blank."""
    if not text.strip():
        raise ValueError("review must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "review is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    return text


def main():
    review = validate(REVIEW)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(review)


if __name__ == "__main__":
    main()
