"""Write a one-line roast of Monday mornings to /output/entry.txt.

One line, 156 characters: a one-star review framing Monday morning as
an unwanted sequel, with last week's unfinished tickets rebranded as
this week's priorities. Pure Python 3.13 standard library,
deterministic, no network, no input read.
"""

import os

LINE = (
    "One star: Monday morning is a sequel nobody asked for — same cast, "
    "harsher lighting, and last week's unfinished tickets rebranded as "
    "this week's priorities."
)


def main():
    # Exactly one line, no trailing newline: the gate counts characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
