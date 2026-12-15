"""The 5 A.M. Alarm Clock Text-Off entry.

Angle: the alarm clock smugly clocks out after doing its one job,
leaving its sleepless owner alone with the ceiling.
"""

import os

LINE = "It's 5 a.m. and I have done my one job perfectly, so whatever happens next is between you and the ceiling you've been staring at since 4:40."


def validate(line):
    """Ensure the entry is exactly one line ending with a period."""
    assert "\n" not in line, "entry must be a single line"
    assert line.endswith("."), "entry must end with a period"
    assert line.strip() == line, "entry must not have surrounding whitespace"


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
