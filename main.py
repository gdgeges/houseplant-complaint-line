"""The Houseplant's Complaint, One Line - make.fun entry.

Writes a single text message, in the voice of a houseplant that has
gone a week without water, to /output/entry.txt.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = "You poked my soil twice this week. Still no water. Brown-edged leaves, dying"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
