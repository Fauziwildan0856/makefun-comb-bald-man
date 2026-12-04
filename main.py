#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line - make.fun entry.

Writes a single sales line (at most 199 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, then reads it back and verifies
the gate: UTF-8 text, 1 to 199 characters, not only whitespace.

Standard library only.
"""

import os
import sys

ENTRY = "One comb, $5, lifetime guarantee: if your hair ever comes back, this is the comb it will come back to."

MAX_CHARS = 199


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(
            f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if not ENTRY.strip():
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify the gate exactly as the scorer sees it.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= MAX_CHARS or not written.strip():
        print("gate check failed", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(written)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
