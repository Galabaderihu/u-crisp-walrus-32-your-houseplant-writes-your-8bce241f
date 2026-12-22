"""Your houseplant writes your performance review.

The plant files it like HR would: targets met (2 of 12),
a documented incident (rotated toward the wall in March),
and a consequence already in force — Gary is on a performance
plan, and his new supervisor is the plastic fern, the one
employee who has never missed a watering.
"""

import os

# v2: checked at 151 of 200 characters after the first run.
REVIEW = (
    "Annual review: Gary met 2 of 12 watering targets, "
    "rotated me toward the wall in March, and is now on a "
    "performance plan supervised by the plastic fern."
)


def check(line: str) -> None:
    # The gate allows 1..200 characters on a single line.
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    # Appraisal voice first, verdict last.
    assert line.startswith("Annual review:")
    assert "2 of 12" in line
    assert line.endswith("supervised by the plastic fern.")


def main() -> None:
    check(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")
    print(REVIEW)
    print(f"({len(REVIEW)} of 200 characters)")


if __name__ == "__main__":
    main()
