#!/usr/bin/env python3
"""Drama Queen Houseplant - one line from a neglected houseplant.

The plant speaks for itself: bought to "bring life to the room", then
forgotten in the corner, dying of thirst while the cactus judges the
owner. Neglect, betrayal, wounded dignity and an open accusation, all
in one line under 140 characters, written to /output/entry.txt.
Pure standard library.
"""

import os

LINE = (
    "You bought me to 'bring life to the room' \u2014 then forgot I was "
    "alive. I am dying of thirst in the corner, and the cactus is "
    "judging you."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only white space, a single line with no trailing newline.
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
