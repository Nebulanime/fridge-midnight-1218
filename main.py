"""make.fun bounty entry: "One Line: The Fridge at Midnight".

Writes the finished one-liner to /output/entry.txt, byte for byte,
with no trailing newline. Standard library only, fully deterministic.
"""

import os
import sys

# The competing entry. Keep this literal byte-identical to the submitted text.
ENTRY = (
    "I opened the fridge at midnight, found one slice of cheese, "
    "and ate it standing up like a raccoon with a mortgage."
)

MAX_CHARS = 280
OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def validate_entry(entry):
    """Raise ValueError unless the entry meets the bounty's rules."""
    if not entry:
        raise ValueError("entry text is empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            "entry text is {} characters; limit is {}".format(len(entry), MAX_CHARS)
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry text must not contain line breaks")


def write_entry(entry):
    """Write the entry verbatim to /output/entry.txt and return its path."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    return path


def main():
    validate_entry(ENTRY)
    write_entry(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
