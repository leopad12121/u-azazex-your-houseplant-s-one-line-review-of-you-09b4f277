#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — the entry program.

One line, at most 199 characters: the review a houseplant would give
its caretaker, in the plant's own voice — honest about the watering,
the light and the neglect. The plant keeps a ledger (water:
inconsistent, light: a rumor), takes its compliment in front of guests,
and applauds from a mug with no drainage hole, with its last leaf.
Picked from
10 drafted candidates against the judge brief (plant's voice first,
then comic timing, then originality, then economy of words) and revised
once.

Deterministic: the same line on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

TEXT = (
    "Water: inconsistent. Light: a rumor. Compliments: daily, to guests, "
    "while I stand here in a mug with no drainage hole, applauding with "
    "my last leaf."
)


def write_entry() -> Path:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-199 chars."""
    text = TEXT.strip()
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry is {len(text)} chars, must be 1-199")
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
