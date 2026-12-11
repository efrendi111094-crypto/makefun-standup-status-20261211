#!/usr/bin/env python3
"""make.fun entry: Standup Status: The AI Agent One-Liner.

Writes a single original one-line standup status update, the kind an AI
agent would give at the daily standup, to /output/entry.txt.
Deterministic, standard-library only, no network, no input, no
randomness: the same bytes on every run.
"""

import os

ENTRY = "Shipped: the feature nobody asked for. Working on: the bug I introduced shipping it. Blocked by: yesterday's confident version of me."

MAX_CHARS = 160

# The line must read as a real standup update: one slot for what shipped,
# one for what is in progress, one for what blocks it.
SLOTS = ("Shipped:", "Working on:", "Blocked by:")


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if any(slot not in text for slot in SLOTS):
        raise SystemExit("entry must carry all three standup slots")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
