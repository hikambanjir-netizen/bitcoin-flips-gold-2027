#!/usr/bin/env python3
"""One Line, 2027: a single-sentence prediction about Bitcoin in 2027.

The call: in March 2027 Bitcoin overtakes gold as the world's largest
asset, and the gold bugs who mocked it at $16,000 end up buying the dip
at $400,000. Bold, dated, and falsifiable — no hedges.
"""

import os

PREDICTION = (
    "In March 2027, Bitcoin overtakes gold as the world's largest "
    "asset — and the gold bugs who laughed at $16,000 quietly buy "
    "the dip at $400,000."
)

MAX_CHARS = 200


def output_file() -> str:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def validate() -> None:
    """Gate self-check: one sentence on one line, at most 200 chars."""
    assert "\n" not in PREDICTION and "\r" not in PREDICTION
    assert 1 <= len(PREDICTION) <= MAX_CHARS, len(PREDICTION)
    assert PREDICTION.endswith("."), "one full sentence, full stop included"


def main() -> None:
    validate()
    target = output_file()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as fh:
        fh.write(PREDICTION)
    print(PREDICTION)


if __name__ == "__main__":
    main()
