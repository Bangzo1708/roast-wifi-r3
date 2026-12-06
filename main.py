#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi (ronde 3).

Writes a single brutal roast of the entrant's own Wi-Fi to /output/entry.txt.
The line is fixed and deterministic: the same bytes on every run.
Gate: UTF-8 text, 1 to 180 characters, not only whitespace.
"""

import os

# The chosen roast, in two beats: first the betrayal (the neighbour's
# signal is stronger in my own bedroom), then the punchline (the router
# I pay for every month only loves the hallway). No trailing newline is
# written, so the file holds exactly this line and nothing else.
ENTRY = (
    "The neighbour's Wi-Fi reaches my bedroom better than my own does "
    "\u2014 I pay every month for a router that only loves the hallway."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
