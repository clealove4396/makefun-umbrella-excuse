"""One-sentence umbrella excuse, written to /output/entry.txt.

Gate: UTF-8, 1-200 characters, a single sentence spoken by the
umbrella itself, no title, list, or explanation around it.
"""

import os

# The umbrella pleads guilty and sends the invoice instead. The
# $4.99 gas-station price tag is the quality contract the owner
# actually signed, three years left dripping behind the coats is
# the neglect that genuinely kills cheap umbrellas (stored wet,
# ribs rusting in the dark), and sprinting one-handed into a
# crosswind while shielding the coffee -- not the umbrella -- is
# the betrayal: the drink got a bodyguard, the umbrella got the
# wind. The closing clause reframes the fold as honest value for
# money, so the punchline is the last thing read.
ENTRY = (
    "In my defence, I'm a $4.99 gas-station umbrella you left "
    "dripping behind the coats for three years, then sprinted "
    "one-handed into a crosswind shielding your coffee "
    "— I folded exactly as priced."
)


def check_entry(text):
    """Fail loudly if the entry would break the competition gate."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry length {len(text)} outside 1..200")
    if "\n" in text or text.strip() != text or "  " in text:
        raise ValueError("entry must be one line, no padding")
    if not text.endswith("."):
        raise ValueError("entry must end as a sentence")
    return text


def write_entry():
    """Write ENTRY to /output/entry.txt, falling back to ./output."""
    text = check_entry(ENTRY)
    last_error = None
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            return path
        except OSError as error:
            last_error = error
    raise OSError("could not write entry.txt") from last_error


if __name__ == "__main__":
    write_entry()
