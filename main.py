#!/usr/bin/env python3
"""Solana One-Liner Open entry: one line pitching the Solana network.

The line pitches the network itself (400 ms block time, no bank in the
middle) to someone who has never used it: no coin, no price, no return.

Deterministic and offline: the line is a fixed constant, stdlib only,
no randomness, no network, no timestamps, no paths in the output.
"""

import os

ENTRY = "Your bank needs three days, a form, and a queue. Solana needs 400 milliseconds \u2014 turns out the queue was the only thing the bank was selling."

# Gate guard: the entry must be 1-200 characters of non-whitespace text.
assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry fails the gate"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
