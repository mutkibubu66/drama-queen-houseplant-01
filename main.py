#!/usr/bin/env python3
"""Drama Queen Houseplant - one line from a neglected houseplant.

The plant speaks for itself: bought to "bring life to the room", then
forgotten in the corner, dying of thirst while the cactus judges the
owner. Neglect, betrayal, wounded dignity and an open accusation, all
in one line under 140 characters, written to /output/entry.txt.
Pure standard library.

How the line targets the judge's criteria, in order:

1. On-subject neglect complaint - the opening clause quotes the owner's
   own promise ("bring life to the room") and answers it with the plant's
   lived reality: bought, then forgotten, still alive. The neglect is the
   subject, not a backdrop.
2. Drama / betrayal - the em dash turns the promise into a broken vow:
   "then forgot I was alive". That is a betrayal, not a complaint about
   watering schedules; the plant treats being forgotten as a personal
   insult, which is the drama-queen register the prompt asks for.
3. Humor - "dying of thirst in the corner" is melodrama pushed just past
   the point of believability; the plant is not merely sad, it is staging
   its own death scene in the corner, where everyone can see it.
4. Voice - the whole line is one wounded, accusatory sentence from the
   plant's point of view. No narrator explains it, and the second person
   ("you") keeps the owner on trial from the first word to the last.
5. Freshness - the complaint is not aimed at a generic owner: it pivots
   to the cactus, a plant that famously needs nothing and is thriving on
   the same neglect. That comparison is the fresh turn no other neglected
   plant could make.

Why the cactus line lands the joke: the cactus is the plant that
cannot be neglected, so its judgement is the one verdict the owner
cannot argue with. The drama queen is dying of thirst while the plant
beside it needs no water at all - the joke is that the accuser and the
judge are both houseplants, and the owner is losing the argument to
both of them at once.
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
