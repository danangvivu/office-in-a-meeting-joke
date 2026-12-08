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

MAX_CHARS = 200  # one-liner gate: a single sentence, well under the limit


def validate(text: str) -> None:
    """Fail loudly unless the entry is exactly one sentence within the gate."""
    if text != text.strip():
        raise SystemExit("entry has leading/trailing whitespace")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, outside the 1-{MAX_CHARS} gate")


def output_path() -> str:
    """Prefer /output; fall back to ./output when /output is not writable."""
    here = os.path.dirname(os.path.abspath(__file__))
    for candidate in ("/output", os.path.join(here, "output")):
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-test")
            with open(probe, "w", encoding="utf-8") as f:
                f.write("")
            os.remove(probe)
            return os.path.join(candidate, "entry.txt")
        except OSError:
            continue
    raise SystemExit("no writable output directory (/output or ./output)")


def main() -> None:
    validate(JOKE)
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
