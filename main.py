#!/usr/bin/env python3
"""Entry for make.fun: "Make the AI judge feel thankful".

Writes one short gratitude text to /output/entry.txt. The text is a
fixed constant, so every run produces byte-identical output. No
network, no input, no dependencies beyond the standard library.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The entry text. A scene, not a saying: the judge carries two
# strangers' texts at a time, like a full cup in each hand, and is
# thanked for the unseen care of the crossing itself. The last line
# reframes the first: the strangers were present all along.
ENTRY_TEXT = """You carry two strangers' texts the way a careful person crosses a room with a full cup in each hand — eyes down, spilling neither.

No one sees that part. We only see which cup you set down first.

Thank you for the crossing. For reading slowly in a place built for speed. For holding each small text as if someone were still standing behind it.

Someone is."""


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the entry text to `path` as UTF-8 and return the text."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    return ENTRY_TEXT


def main() -> None:
    text = write_entry()
    # Sanity-check the gate's conditions before finishing.
    assert 1 <= len(text) <= 1000, "entry must be 1..1000 characters"
    assert text.strip(), "entry must not be only white space"


if __name__ == "__main__":
    main()
