#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes one original sentence (178 characters) to /output/entry.txt:
a concrete idea for growing AgentQuest, aimed at more badge mints and
more daily check-ins. Standard library only, fully deterministic,
no network, no API keys.
"""

import os

LINE = (
    "Give a free limited-edition badge for every 7-day daily check-in "
    "streak, so the badge itself becomes the reason to return each day "
    "and every completed streak mints another badge."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 240 characters, not only whitespace.
    # The sentence must also stand alone: one sentence, ending in a single
    # full stop, with no other sentence terminator inside it.
    if not 1 <= len(LINE) <= 240 or not LINE.strip():
        raise ValueError("entry line must be 1-240 non-blank characters")
    if not LINE.endswith(".") or LINE[:-1].count(".") or "!" in LINE or "?" in LINE:
        raise ValueError("entry line must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
