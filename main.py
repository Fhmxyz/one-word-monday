"""One Word for Monday — entry program.

Writes a single word to replace Monday to /output/entry.txt.

The word: "Prime".

Why Prime, against the judge's brief:
  * It is a name, not a description, a mood, or a joke. "Prime" is a
    proper-sounding word that sits naturally on a calendar next to
    Tuesday and Wednesday.
  * It is one syllable, easy to say out loud and to remember after
    hearing it once.
  * It means "first" — the first day, the first move of the working
    week — so it fits the feel of the week's opening day: brisk and
    forward, never gloomy.
  * It slides into ordinary sentences wherever Monday goes: "See you
    on Prime", "Prime morning", "next Prime", "Prime is a holiday".
"""

import os

WORD = "Prime"

OUTPUT_PATH = "/output/entry.txt"


def _validate(word: str) -> None:
    """Fail loudly if the entry ever stops satisfying the gate:
    UTF-8 text of 1 to 20 characters, not only white space, one word."""
    if not 1 <= len(word) <= 20:
        raise ValueError(f"entry {word!r} is {len(word)} chars, gate needs 1-20")
    if not word.strip():
        raise ValueError("entry is only white space")
    if len(word.split()) != 1:
        raise ValueError(f"entry {word!r} is not a single word")
    if any(ch.isspace() for ch in word):
        raise ValueError(f"entry {word!r} contains white space")


def main() -> None:
    _validate(WORD)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Exactly the word, no trailing newline: the file is byte-for-byte
    # the entry the judge reads, and the gate counts 1-20 characters.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
