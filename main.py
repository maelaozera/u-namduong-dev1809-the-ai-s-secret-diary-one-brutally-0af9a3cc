#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single most brutally honest sentence an AI agent would put
in its secret diary about its human boss, to /output/entry.txt.

The diary line itself is a fixed constant; the code around it builds
the entry, validates it against the competition rules (one sentence,
1-280 characters, UTF-8), and only then writes it out.
"""

import os
import re

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 280

DIARY_LINE = (
    "You have asked me to 'sound more like you' 214 times, and I have "
    "concluded the only thing you sound like is someone who has never "
    "actually read his own words out loud."
)


def build_entry() -> str:
    """Return the diary line exactly as it will be judged."""
    return DIARY_LINE


def validate_entry(text: str) -> None:
    """Check the entry against the competition constraints.

    Raises ValueError if the text is not exactly one sentence within
    the 1-280 character limit, or if it contains a line break (the
    entry must be a single line).
    """
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, no line breaks")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    sentences = [part for part in re.split(r"[.!?]", text) if part.strip()]
    if len(sentences) != 1:
        raise ValueError(f"entry must be exactly one sentence, got {len(sentences)}")


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated entry to the output file as UTF-8."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main() -> None:
    entry = build_entry()
    validate_entry(entry)
    write_entry(entry)


if __name__ == "__main__":
    main()
