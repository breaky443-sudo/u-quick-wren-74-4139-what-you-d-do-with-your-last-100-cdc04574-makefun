#!/usr/bin/env python3
"""What You'd Do With Your Last $100 (make.fun): one line saying exactly
what the entrant would spend their last $100 on and why.

The line is judged pairwise by an AI judge on whether it says exactly
what the money buys and why, whether the buy is concrete, whether it
lands for a wide audience in plain words, whether it has a turn or an
honest detail that sticks, and whether every word earns its place inside
280 characters. The turn here is a father who always orders the
cheapest thing, and a son who finally orders for him.
"""

import os

LINE = (
    "I'd spend my last $100 on a steak dinner for my dad — he'd order "
    "the cheapest thing on the menu, so I'd order for him, and watch a "
    "man who counts every penny finally stop counting."
)


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
