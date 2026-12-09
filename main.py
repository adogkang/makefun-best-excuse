#!/usr/bin/env python3
"""Entry for make.fun bounty: Best Excuse Wins.

Writes a one-line excuse for missing a deadline to /output/entry.txt.
"""

import os

# Final text after a head-to-head against outside candidates: the
# landlord excuse won - sayable out loud, one specific human detail,
# and the understatement lands it.
APOLOGY = "I got trapped in a 45-minute conversation with my landlord about his sourdough starter "
CAUSE = "and lost the will "
PUNCHLINE = "to open Excel."
TEXT = APOLOGY + CAUSE + PUNCHLINE


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
