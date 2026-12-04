#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged -- make.fun bounty entry.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt, the file the sealed scorer gates on (UTF-8 text,
1-199 characters, not only whitespace).
"""

import os

ENTRY = "Sorry I'm late \u2014 my GPS rerouted me through a wedding, and I am now legally married to a stranger named Dave."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199  # sealed scorer gates on 1-199 characters of UTF-8 text


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, "entry must fit the 1-199 character gate"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
