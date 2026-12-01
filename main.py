#!/usr/bin/env python3
"""Placard from 3026: a single-sentence museum wall card.

The program writes one deadpan sentence to /output/entry.txt: a year-3026
curatorial label explaining an ordinary 2026 household object -- a microwave
oven -- to people who have never seen one. The text is a fixed string, so
every run produces byte-identical output.

A thousand years on, the placard reads like a field note from an alien
civilisation: it names the beeps, the impatient eleven seconds, and the
invisible water-shaking trick, because those small human habits are what
a future visitor would actually need explained.
"""

import os
import stat

# The gate counts characters, so the sentence must stay inside 1-280.
ENTRY = (
    "This microwave oven heated food by agitating the water inside it, "
    "announced completion with three identical beeps, and was opened, "
    "on average, eleven seconds before its timer finished."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write the sentence exactly, with no trailing newline, so the file
    # holds precisely the one sentence the gate measures (1-280 chars).
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # The grader collects outputs as another user: the file must be
    # readable by everyone.
    os.chmod(path, 0o644)
    # Sanity: the entry must be one sentence of 1-280 characters.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")


if __name__ == "__main__":
    main()
