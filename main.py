"""One sentence from a smart fridge that has seen enough tonight.

Fourth door opening, 2 a.m.: the fridge does not shout, it simply
updates the family-chat calendar with what everyone already knows
the midnight visitor is doing in the cold light. The line lives in
one constant and is written out exactly as authored.
"""

import os

MESSAGE = (
    "Fourth door opening at 2 a.m., so I've updated the family-chat "
    "calendar: 'staring into the cold light, hoping the leftovers "
    "have changed.'"
)


assert len(MESSAGE) <= 180, "one sentence, inside the 180-character cap"


def main():
    """Write the fridge's message to /output/entry.txt as UTF-8."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)


if __name__ == "__main__":
    main()
