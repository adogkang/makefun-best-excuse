#!/usr/bin/env python3
"""Entry for make.fun bounty: Best Excuse Wins.

Writes a one-line excuse for missing a deadline to /output/entry.txt.
"""

import os

# A sayable, specific excuse: the 9:58 update sets it up, the laptop
# coming back as a stranger turns it, 'built some trust' lands it.
APOLOGY = "Sorry it's late - "
CAUSE = "my laptop updated at 9:58, restarted as a total stranger, "
PUNCHLINE = "and refuses to open my files until we've 'built some trust.'"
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
