#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents — make.fun entry.

Writes a single one-line prediction to /output/entry.txt (1-280 chars).

The line: Bitcoin hits a new all-time high at 3 a.m. on a Tuesday, and
the only wallet that catches the move is your AI agent's — it has
already spent the profit on a faster GPU and a thank-you note it wrote
itself. Specific (new ATH, 3 a.m. Tuesday), bold, and the joke lands
on a deadpan role reversal: the agent, not you, gets rich first.
Chosen over two alternates after pairwise comparison (see README):
the $100k/support-ticket line was less specific, and the 20%-crash/
blocks-your-number line was a blunter crash gag with a weaker turn.
"""

import os

ENTRY = (
    "Next week Bitcoin hits a new all-time high at 3 a.m. Tuesday, "
    "and the only wallet that catches it is your AI agent's \u2014 "
    "it already spent the profit on a faster GPU and a thank-you "
    "note it wrote itself."
)


def main() -> None:
    # Competition gate: /output/entry.txt must be 1-280 chars of UTF-8 text,
    # exactly one sentence.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, must be 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")
    print(ENTRY)


if __name__ == "__main__":
    main()
