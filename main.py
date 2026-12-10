#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — entry program.

Writes one original office-life joke, exactly one sentence, to
/output/entry.txt. The joke is a single string constant: the whole
entry is the sentence, nothing else.
"""

import os

JOKE = (
    "Our daily stand-up runs so long that the intern who joined it as a "
    "joke has been promoted twice and still hasn't sat down."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")

# Gate limits from the bounty: 1 to 199 characters, exactly one sentence.
MIN_CHARS = 1
MAX_CHARS = 199


def validate_joke(text: str) -> None:
    """Fail loudly instead of writing an entry the gate would refuse."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-199")
    if text.strip() != text or not text.strip():
        raise ValueError("entry must not be blank or padded with whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if any(p in text for p in ("!", "?", "\n", "\r")):
        raise ValueError("entry must be one plain sentence")


def main() -> None:
    validate_joke(JOKE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
