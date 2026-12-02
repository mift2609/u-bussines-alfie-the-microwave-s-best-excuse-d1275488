#!/usr/bin/env python3
"""The Microwave's Best Excuse — entry program.

Writes one line, the excuse a microwave gives when it has stopped
heating the food but keeps spinning, to /output/entry.txt. The sealed
gate requires UTF-8 text of 1 to 280 characters, a single line, not
only white space.

Python 3.13, standard library only. No network, no input files.
"""

import os

# Sealed gate for this bounty: 1 to 280 characters, one line.
MAX_CHARS = 280

EXCUSE = "I gave your dinner a full spin class and a light show \u2014 heating it was above my pay grade."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = EXCUSE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
