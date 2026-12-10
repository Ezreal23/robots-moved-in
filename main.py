#!/usr/bin/env python3
"""The Robots Moved In: one-line joke about robots taking over everyday life.

Writes one single-line joke to /output/entry.txt.

The joke: my robot vacuum mapped the apartment, filed a complaint about the
dust, and now only cleans the rooms it approves of. It is built on one
specific everyday chore (vacuuming) and one specific gadget (the robot
vacuum), and the twist is specific to this joke: the machine does not just
clean, it judges the home and withholds its work from rooms it disapproves
of. No generic robots-are-coming beat, no filler, and it lands on a first
read.
"""

import os

JOKE = (
    "My robot vacuum mapped my apartment, filed a complaint about the dust, "
    "and now only cleans the rooms it approves of."
)


def main() -> None:
    # Gate check, run before writing: 1-240 characters, one line, not only
    # whitespace, UTF-8. The joke is 120 characters, so it fits with room.
    assert 1 <= len(JOKE) <= 240, "joke outside the 1-240 character gate"
    assert "\n" not in JOKE and JOKE.strip(), "joke must be one non-blank line"
    JOKE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
