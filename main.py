"""Umbrella excuse entry: one sentence, written to /output/entry.txt.

The competition gate is UTF-8 text of 1 to 200 characters, a single
sentence in the umbrella's own voice, with no title or explanation.
"""

import os

# The umbrella pleads guilty and sends the invoice instead. The price
# tag is the quality contract, three years left dripping behind the
# coats is the neglect that actually kills cheap umbrellas, and
# sprinting one-handed into a crosswind while guarding the coffee —
# not the umbrella — is the betrayal. The closing clause reframes
# the fold as honest value, so the punchline is the last thing read.
ENTRY = (
    "In my defence, I'm a $4.99 gas-station umbrella you left dripping "
    "behind the coats for three years, then sprinted one-handed into "
    "a crosswind guarding your coffee — I folded exactly as priced."
)


def write_entry():
    """Write ENTRY to /output/entry.txt, falling back to ./output."""
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    assert ENTRY.endswith(".")
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    write_entry()
