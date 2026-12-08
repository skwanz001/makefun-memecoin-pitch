#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry for make.fun.

Writes a single invented memecoin pitch to /output/entry.txt.

The pitch: NapCoin. The angle is sleep as the one market that never
crashes -- a straight-faced promise ("earn it by doing absolutely
nothing") whose payoff lands in one beat, and whose name is short
enough to repeat the next day. No dog, no moon, no rocket: the joke is
the coin taking itself completely seriously about napping.

Stdlib only: the grading sandbox installs nothing.
"""

import os

# The entry: one sentence, 98 characters, ASCII only.
PITCH = (
    "NapCoin: earn it by doing absolutely nothing, "
    "because sleep is the only market that never crashes."
)


def main() -> None:
    # Self-check against the sealed scorer's gate: UTF-8 text of
    # 1 to 160 characters, not only white space.
    assert 1 <= len(PITCH) <= 160, f"pitch is {len(PITCH)} chars"
    assert PITCH.strip(), "pitch must not be only white space"
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
