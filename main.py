"""Entry for make.fun bounty: One Line: The Moon's Review of Earth.

Writes a single line, in the voice of the Moon reviewing Earth, to
/output/entry.txt. Python 3.13 standard library only.
"""

import os

ENTRY = (
    "Four billion years pulling your tides, and the one species that "
    "stares back only notices me when I'm full. Two stars."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= 140, f"entry is {len(text)} chars, over the 140 limit"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
