"""Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse.

Writes one sentence, in the umbrella's own voice, to /output/entry.txt.
The gate is UTF-8 text of 1 to 200 characters.
"""

import os

# The umbrella does not deny folding; it itemises the grievance like a
# receipt. The $4.99 gas-station price tag sets the quality bar, three
# years dripping in the hallway is the neglect, and the owner sprinting
# one-handed into a crosswind while protecting the coffee — not the
# umbrella — is the betrayal. The punch reframes the failure as honest
# pricing: "I folded exactly as priced", and nothing follows it.
ENTRY = (
    "In my defence, I'm a $4.99 gas-station umbrella you left dripping "
    "in the hallway three years, then sprinted one-handed into a "
    "crosswind while protecting your coffee — I folded exactly as priced."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
