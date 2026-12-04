#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, a single sentence, to
/output/entry.txt (or $MAKEFUN_OUTPUT/entry.txt when set).
Python 3 standard library only; deterministic output.
"""

import os

JOKE = (
    "HR replaced the water cooler with a Slack channel, so now office "
    "gossip has a search function and HR has the receipts."
)


def validate(text):
    """Gate guard: entry must be UTF-8 text of 1-199 characters,
    not only white space, and exactly one sentence."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (1 <= len(text) <= 199):
        raise ValueError("entry is %d characters, must be 1-199" % len(text))
    if not text.strip():
        raise ValueError("entry is only white space")
    if text.strip().count(".") != 1 or not text.strip().endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")
    return True


def main():
    validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    print("Wrote %s (%d characters)" % (path, len(JOKE)))


if __name__ == "__main__":
    main()
