#!/usr/bin/env python3
"""The Office One-Liner Open.

One short line about office life: a fake Slack status that becomes a real
meeting. Setup, turn, punchline last — the speaker acts (fakes the status)
and pays (has to sit through the real meeting it caused).
"""

import os

JOKE = (
    "I set my Slack status to 'in a meeting' for three hours so nobody would "
    "ping me \u2014 my manager Dan booked a real meeting to check on my "
    "meeting, and I had to sit through it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
