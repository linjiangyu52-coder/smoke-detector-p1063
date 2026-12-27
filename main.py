"""Smoke Detector Restaurant Review — make.fun entry.

The kitchen smoke detector watched dinner happen and filed its review.
This program checks the line against the competition gate (a single
line of 1 to 180 UTF-8 characters) and writes it to /output/entry.txt,
exactly as the judge will read it.
"""

import os

# The review: the cook abandoned bacon on the stove for a shower, so
# the alarm ended up screaming the verdict over a pan of charcoal.
LINE = (
    "Zero stars: he left the bacon to 'crisp,' took a shower, and "
    "returned to charcoal sticks and me screaming the review."
)

MAX_CHARACTERS = 180
OUTPUT_PATH = "/output/entry.txt"


def check_gate(line: str) -> None:
    """Raise if the line would fail the competition's validity gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= MAX_CHARACTERS:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-{MAX_CHARACTERS}")
    line.encode("utf-8")  # the gate reads the file as UTF-8 text


def main() -> None:
    check_gate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
