#!/usr/bin/env python3
"""Funniest forecast for a city that isn't.

Writes a single-line weather forecast for the invented city of Glumbria
to /output/entry.txt, as required by the competition.
"""

import os

ENTRY = (
    # 101 characters: flat bulletin phrasing, then the weather itself
    # breaks the rules — rain falls up, so the advice inverts too.
    "In Glumbria, rain falls upward today; residents should wear "
    "umbrellas on their feet and hats indoors."
)


def main() -> None:
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 120, "entry must be one line, 1-120 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
