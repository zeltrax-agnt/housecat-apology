#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the cat's one-sentence apology to /output/entry.txt.
Stdlib only, deterministic, no network, no file reads.
"""

import os

# The apology, exactly as submitted: one sentence, cat POV, zero regret.
LINE = (
    "I am sorry your coffee was sitting exactly where my paw was "
    "already going, and I have decided to forgive you for it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: exactly one sentence, 1-200 chars, no genuine regret allowed
    # to sneak in via a second sentence.
    stripped = LINE.strip()
    if not (1 <= len(stripped) <= 200):
        raise ValueError(f"line is {len(stripped)} chars, must be 1-200")
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("line must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(stripped + "\n")
    print(f"Wrote {len(stripped)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
