#!/usr/bin/env python3
"""One sentence that makes a stranger smile — the entry program.

One sentence, at most 280 characters, that would make a complete
stranger smile: a stranger's laugh reminds a man three tables away
that he used to be funny too, and now he is smiling at his soup like
it told the joke. Picked from 10 drafted candidates against the judge
brief (genuine warmth first, then wit, then originality, then one
sentence with no links) and revised once.

Deterministic: the same sentence on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

TEXT = (
    "Your laugh just reminded a man three tables away that he used to be "
    "funny too - now he's smiling at his soup like it told the joke."
)


def write_entry() -> Path:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-280 chars."""
    text = TEXT.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} chars, must be 1-280")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    print(write_entry())
