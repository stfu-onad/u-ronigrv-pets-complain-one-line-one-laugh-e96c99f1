#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes a single complaint, in a cat's voice, to /output/entry.txt.
The line must be 1-140 UTF-8 characters, one tight joke, no setup.
"""
import os

LINE = (
    "You spent $40 on a cat tree, then got mad when I slept on your laptop "
    "\u2014 the laptop is warm, the tree is a rumor."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text == text.strip() and "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
