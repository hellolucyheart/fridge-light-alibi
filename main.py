"""Write one fridge-light confession to /output/entry.txt.

The light names the stolen leftover, repeats the excuse whispered
with the door open, and points the breakfast blame at the dog --
who, in the final turn, turns out to have hired the light itself
as his alibi.
"""

import os

LINE = (
    "At 3 a.m. I lit you eating your roommate's last cold "
    "pepperoni slice, whispering 'quality control'; blame the "
    "dog at breakfast—he just hired me as his alibi."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    # Every beat the brief asks for, in order: the hour, the
    # leftover, the excuse, the blame, and the turn.
    for beat in ("3 a.m.", "pepperoni slice", "quality control",
                 "blame the dog at breakfast", "his alibi"):
        assert beat in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
