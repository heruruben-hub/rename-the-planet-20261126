#!/usr/bin/env python3
"""Write the Rename the Planet entry to /output/entry.txt.

One line, under 200 characters: a funny new name for Mars and the why,
in the same breath.

The joke: Mars is red like the dating app's flame, dusty and deserted like
a dead profile, and after four billion years it still hasn't matched with
anyone — so the new name earns itself.
"""

import os

ENTRY = "Rename Mars 'Tinder' — red, dusty, and after four billion years, still no match."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
