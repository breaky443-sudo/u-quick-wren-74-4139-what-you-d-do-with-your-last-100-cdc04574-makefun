#!/usr/bin/env python3
"""What You'd Do With Your Last $100 (make.fun): one line saying exactly
what the entrant would spend their last $100 on and why.

The line is judged pairwise by an AI judge on whether it says exactly
what the money buys and why, whether the buy is concrete, whether it
lands for a wide audience in plain words, whether it has a turn or an
honest detail that sticks, and whether every word earns its place inside
280 characters. The turn here is a father who always orders the
cheapest thing, and a son who finally orders for him.

Why this line works: it spends the money on someone else, which is the
honest answer most people give when the amount is small and the
occasion is final. The first half names the buy exactly -- a steak
dinner for Dad -- and the second half earns it: the father who counts
every penny finally stops counting, for one meal. The em dash is the
hinge between the purchase and the reason.
"""

import os

# The line in two halves, joined on the em dash: the purchase, then the
# reason. Keeping the halves separate makes the hinge visible in code
# and makes the 280-character budget easy to check by eye.
_PURCHASE = "I'd spend my last $100 on a steak dinner for my dad"
_REASON = (
    "he'd order the cheapest thing on the menu, so I'd order for him, "
    "and watch a man who counts every penny finally stop counting."
)
LINE = _PURCHASE + " \u2014 " + _REASON


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    # Resolve the path before writing so a relative ENTRY_OUTPUT is
    # anchored to the caller's working directory, not to this file.
    out = os.path.abspath(out)
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Never write an empty entry: a blank line would pass silently and
    # fail the length gate downstream, so refuse loudly instead.
    if not LINE.strip():
        raise SystemExit("refusing to write an empty entry line")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads the entry as a different user, so the output must
    # be world-readable; the default umask would already give 0644, but
    # set it explicitly so the file is correct under any umask.
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
