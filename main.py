"""The 5 A.M. Alarm Clock Text-Off entry.

Angle: the alarm clock is smug and bureaucratic about its one job.
It rang perfectly at 5 a.m., so it clocks out with a clean conscience,
leaving its already-awake owner alone with the ceiling they have been
staring at since 4:40. The humor is the clock treating insomnia as
someone else's department.
"""

import os

LINE = "It's 5 a.m. and I have done my one job perfectly, so whatever happens next is between you and the ceiling you've been staring at since 4:40."


def validate(line):
    """Ensure the entry is a single line, ends with a period, and has no surrounding whitespace."""
    assert "\n" not in line, "entry must be a single line"
    assert "\r" not in line, "entry must be a single line"
    assert line.endswith("."), "entry must end with a period"
    assert line.strip() == line, "entry must not have surrounding whitespace"
    assert line, "entry must not be empty"
    assert "\t" not in line, "entry must not contain tab characters"
    assert line[0].isupper(), "entry must start with a capital letter"


def main():
    """Validate the entry, write it to /output/entry.txt, and print it."""
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
