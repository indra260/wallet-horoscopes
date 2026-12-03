"""Wallet horoscope for next week.

Writes the winning one-line horoscope to /output/entry.txt.
Deterministic: the line is a fixed constant, so every run produces
byte-identical output. No randomness, no network, no clock, no input
files; the only I/O is the single output write. Python 3 stdlib only.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# Duel winner (19 words, 105 characters): the horoscope trope of a
# lucky number is subverted into the week's real behaviour — the
# compulsive refreshing of a dead chart. Specific number (7), twist
# in the last clause, deadpan throughout.
LINE = (
    "Next week, your wallet's lucky number is 7: the number of "
    "times you'll refresh a dead chart before lunch."
)


def main() -> None:
    # The gate allows 1-140 characters and at most 20 words; the line
    # is written exactly, with no trailing newline, to keep the entry
    # as short as possible (fewer bytes wins an exact tie).
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert len(LINE.split()) <= 20, "entry must be at most 20 words"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
