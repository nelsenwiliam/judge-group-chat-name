#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI -- make.fun entry.

Writes one short funny group chat name (at most 140 characters) to
``<MAKEFUN_OUTPUT_DIR>/entry.txt``: the name for the chat between
the author and the make.fun judge AI.

The name reads like a real group chat title, not a slogan: a headcount
of the chat's two members with the honest twist that, against this
judge, there is no appeal. Funny on the first read, and it needs no
explanation to land.
"""

import os

# One line, 28 characters. The group chat name itself.
NAME = "1 Human, 1 Judge, 0 Appeals"


MAX_CHARS = 140


def validate(text):
    """Check the entry against the competition gate before writing it."""
    if not text or text.isspace():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d characters, over the %d-character cap"
                         % (len(text), MAX_CHARS))
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    text = validate(NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
