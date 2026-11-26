#!/usr/bin/env python3
"""The Worst App Idea Ever Pitched — make.fun entry V1.

Writes one fixed pitch sentence (158 code points, one sentence) to
/output/entry.txt. Deterministic, no network, standard library only.
"""

import os

TEXT = (
    "SnoreSync records your snoring, auto-tunes it into lullabies, "
    "and plays it back while you sleep, so you can finally enjoy "
    "your own snoring in perfect harmony."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
