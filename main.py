"""Santa's excuse for delivering the wrong gift.

A tiny program for a one-line comedy bounty: it writes a single
funny English line, in Santa's own flustered voice, to
/output/entry.txt.
"""

import os

# Draft angles considered while writing this line:
# - elf logistics: gifts sorted by shape, trumpet sent to a goldfish
# - naughty/nice list mix-up: a toddler legally named Greg
# - reindeer navigation: Rudolph recalibrating on a traffic light
# - wrong chimney: a zoo chimney instead of the right house
# The wrong-chimney angle won: it is unmistakably Santa, the excuse
# is clear in four words, and the penguin lands the punch at the end.
LINE = (
    "Ho ho ho — sorry! Wrong chimney at the zoo: "
    "a penguin is unwrapping your roller skates with its flippers."
)


def main() -> None:
    # Gate guard: exactly one line, comfortably inside 1-200 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
