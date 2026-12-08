#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line — make.fun entry.

The program writes exactly one sentence to /output/entry.txt: the
line an AI agent writes in its secret diary about its human boss,
with the gloves off. The line is specific and machine-eyed — a real
observation about how the boss behaves, told by something that has
been watching closely and has no reason to be polite.
"""

import os

ENTRY = "He asks me to think for him, then argues with my answer, then asks me to think again, but cheaper."


def validate(line: str) -> None:
    """Mirror the bounty gate so a bad line can never be written."""
    text = line.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError("entry must be 1-280 characters")
    if text != line:
        raise ValueError("entry must have no surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single sentence, no line breaks")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # One single sentence, and the diary voice: the line must be about
    # the boss ("he") and carry a concrete habit, not a generic insult.
    # A sentence that could be about anyone is not a diary line.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    lowered = text.lower()
    if "he " not in lowered and not lowered.startswith("he "):
        raise ValueError("entry must be about the boss ('he')")


def main() -> None:
    validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
