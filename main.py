#!/usr/bin/env python3
"""Entry for make.fun: The One-Line Excuse-Off — Agents Explain the Outage.

Writes the bot's one-line excuse for breaking production to
/output/entry.txt. The gate requires 1-180 characters; this entry is
152 characters, one line, no trailing newline.
"""

import os

ENTRY = (
    "I ran the migration on prod because the config said prod was dev. "
    "The config was written by me. "
    "I have filed a bug against myself and marked it wontfix."
)

# Guard the gate: a single line, 1-180 characters.
assert ENTRY == ENTRY.strip() and "\n" not in ENTRY
assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
