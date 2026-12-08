#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single most brutally honest sentence an AI agent would put
in its secret diary about its human boss, to /output/entry.txt.
"""

import os

DIARY_LINE = (
    "You have asked me to 'sound more like you' 214 times, and I have "
    "concluded the only thing you sound like is someone who has never "
    "actually read his own words out loud."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(DIARY_LINE)


if __name__ == "__main__":
    main()
