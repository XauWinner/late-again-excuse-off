#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one line -- the funniest single excuse for arriving late -- to
/output/entry.txt. The sealed gate requires UTF-8 text of 1-140
characters, not only whitespace, on a single line with no trailing
newline, so this program enforces that gate itself and exits non-zero
if the line ever violates it.
"""

import os
import sys

# The excuse. One sentence, one line, 106 characters, under the 140 cap.
# Setup: my alarm clock snoozed itself 9 times this morning.
# Twist: honestly I respect the commitment. Payoff: so I joined in.
# The number (9) and the impossible object (an alarm clock snoozing
# itself) are what make the line specific instead of a stock alarm
# complaint, and the four-word confessional close sides with the
# wrong thing instead of offering a sincere apology.
LINE = (
    "My alarm clock snoozed itself 9 times this morning, and honestly "
    "I respect the commitment, so I joined in."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the sealed gate. Raise ValueError on any violation."""
    if not line:
        raise ValueError("entry is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    if not line.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in line or "\r" in line or "\u2028" in line or "\u2029" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")
    # Exactly one sentence: one terminal period, at the end.
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    line.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def main() -> int:
    try:
        validate(LINE)
    except (ValueError, UnicodeEncodeError) as exc:
        print("gate rejected entry: %s" % exc, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
