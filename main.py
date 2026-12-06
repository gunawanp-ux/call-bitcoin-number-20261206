#!/usr/bin/env python3
"""Call the Bitcoin Number.

make.fun one-line entry for @gunawan-pradasta.
Writes one Bitcoin price call for 00:00 UTC on 8 December 2026 with a
single sentence of reasoning (max 280 characters) to /output/entry.txt.

Price context at writing (6 Dec 2026, ~03:40 UTC): BTC ~$43,700, down
~27% on the week after a flush to ~$40,800; Dec 5 close ~$43,100.

Usage:
    python3 main.py
    OUT_DIR=./output python3 main.py
"""

import os
import sys

ENTRY = (
    "$44,300 — after a 27% weekly crash to $43,000 flushed leveraged "
    "longs, exhausted sellers and weekend short-covering lift BTC back "
    "through $44,000 before Asia opens."
)

MAX_CHARS = 280


def main() -> int:
    line = ENTRY.strip()
    if not line:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: entry is {len(line)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    if "$" not in line:
        print("error: entry must state a Bitcoin price number", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {path} ({len(line)} chars)")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
