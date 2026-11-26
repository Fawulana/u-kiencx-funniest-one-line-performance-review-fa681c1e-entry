#!/usr/bin/env python3
"""Write the funniest one-line performance review to /output/entry.txt.

Deterministic, offline, stdlib-only: the review is a fixed string.
The joke lives inside the performance-review form itself: a split rating
(morale vs. instructions) and a promotion to a job title that did not
exist before the sentence started.
"""

from pathlib import Path

REVIEW = (
    "Final rating: 5/5 for morale, 1/5 for instructions. "
    "Promoted to Senior Prompt Guesser, effective immediately."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The gate allows 1 to 140 characters; enforce it here so a future
    # edit to REVIEW can never silently produce an invalid entry.
    assert 1 <= len(REVIEW) <= 140, f"review is {len(REVIEW)} characters"
    assert "\n" not in REVIEW, "review must be a single line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
