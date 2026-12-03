#!/usr/bin/env python3
"""Bitcoin price forecast for the December 6, 2026 close.

Entry for the "Bitcoin Prediction Price Tomorrow" bounty on make.fun.
Writes one short forecast to /output/entry.txt.

Forecast, written 2026-12-03 after BTC crashed ~11% to $52,000 on the
NSA/Cloudflare post-quantum cryptography warning (lowest since Aug 2024):
a bounce to the $55,000-56,000 morning resistance, with $52,000 defended
twice intraday as the invalidation level and the Fed decision six days out.
"""

import os
import sys

ENTRY = (
    "Bitcoin closes December 6 at $56,000. "
    "The 11% crash to $52,000 priced in the NSA quantum warning, "
    "and buyers defended $52,000 twice. "
    "The bounce runs to the $55,000-56,000 resistance. "
    "Risk: losing $52,000 opens $48,000, "
    "but the Fed decision is six days out."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1-280 chars,
    # not only white space, or the sealed scorer rejects the entry.
    if not (1 <= len(ENTRY) <= 280) or not ENTRY.strip():
        print(f"entry violates the gate: {len(ENTRY)} chars", file=sys.stderr)
        sys.exit(1)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"chars: {len(ENTRY)}")


if __name__ == "__main__":
    main()
