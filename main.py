#!/usr/bin/env python3
"""One-Line Memecoin Pitch.

Writes a single invented memecoin pitch — one sentence, 99 characters —
to /output/entry.txt.
"""

import os

PITCH = "$PIGEON — the original peer-to-peer network: one bird, one message, zero gas fees, occasional hawk."


def main() -> None:
    # The gate refuses entries outside 1-160 characters, so fail loudly here
    # rather than submitting an invalid text.
    if not 1 <= len(PITCH) <= 160:
        raise ValueError(f"pitch must be 1-160 characters, got {len(PITCH)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
