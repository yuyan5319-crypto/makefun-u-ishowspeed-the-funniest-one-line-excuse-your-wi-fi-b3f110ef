#!/usr/bin/env python3
"""Write the router's one-line excuse to the output entry file.

The joke is told in the router's own voice: it denies dropping the
connection, blames its four blinking status lights for "closing their
eyes", and confesses it was really covering for the household's smart
appliances gossiping about the owner's late-night snacking.
"""

import os
import re

# "3 a.m." sits at the very end on purpose: mid-sentence, its final
# period plus a space would read as a second sentence to a naive
# sentence counter, and the brief asks for exactly one line.
LINE = (
    "I swear I didn't drop you — I just shut all four blinking eyes "
    "for one second because your smart fridge was about to snitch to "
    "the doorbell about your cheese raids at 3 a.m."
)

MAX_CHARS = 200


def check(line: str) -> None:
    """Fail loudly rather than ship a line the gate would refuse."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    # Count sentence-ending punctuation only when followed by space or
    # end-of-text, so abbreviations like "a.m." are not miscounted.
    if len(re.findall(r"[.!?](?:\s|$)", line)) != 1:
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Read back what actually landed on disk and re-validate it.
    with open(path, encoding="utf-8") as fh:
        check(fh.read().strip())


if __name__ == "__main__":
    main()
