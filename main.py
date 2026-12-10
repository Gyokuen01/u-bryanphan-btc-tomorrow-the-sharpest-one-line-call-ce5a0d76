#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes the entry's single-line BTC/USD close call for tomorrow
(11 Dec 2026) to /output/entry.txt. Pure standard library, no network,
fully deterministic: every run produces byte-identical output.
"""

import os

ENTRY = (
    "Bitcoin closes tomorrow at $52,400 as November CPI prints -0.1% "
    "and forces traders to price out the Fed's two 2027 hikes."
)

MAX_LEN = 160
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_LEN:
        raise SystemExit(
            "entry length %d outside 1-%d characters" % (len(ENTRY), MAX_LEN)
        )
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
