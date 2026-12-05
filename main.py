#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes one line — the excuse a developer blurts out the instant the
production database is gone — to /output/entry.txt, then self-checks the
competition gate: UTF-8 text of 1 to 140 characters, not only whitespace.
"""

import os
import sys

ENTRY = (
    "Good news: the replica is fine. Bad news: the replica was "
    "replicating the delete. Great news: I learned something today."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("gate FAIL: entry is empty", file=sys.stderr)
        return 1
    if len(text) > 140:
        print(f"gate FAIL: entry is {len(text)} chars (> 140)", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)

    # Self-check: read back and verify the gate on the written file.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if not (1 <= len(written) <= 140) or not written.strip():
        print("gate FAIL: written entry does not pass the gate", file=sys.stderr)
        return 1

    # Length alone is not proof the line survived the trip to disk.
    # An excuse only lands if every word arrives intact, so demand an
    # exact round trip: what we read back must equal what we meant.
    if written != text:
        print("gate FAIL: written entry differs from the intended line", file=sys.stderr)
        return 1

    print(f"gate PASS: {len(written)} chars")
    print(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
