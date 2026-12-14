#!/usr/bin/env python3
"""The Honest Excuse.

Writes one excuse to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib only:
no network, no random, no clock, no model call.

Built to the published judge criteria, in order:
1. Funny first: 'nearly' turns out to have been doing unpaid
   overtime in the standup sentence all week.
2. Honest, slightly too honest to be safe: the speaker admits
   doing only the easy 80% on Monday and repeating 'nearly
   there' for three standups before opening the hard part
   13 minutes before the Friday deadline.
3. A recognisable working week: Monday's easy 80%, standups
   Tuesday to Thursday, and the 4:47pm Friday panic.
It blames no one else and complains about nothing, so the
confession itself is what might get the speaker off the hook.
"""

import os
import sys

ENTRY = (
    "Honestly, I did the easy 80% on Monday, told standup "
    "'nearly there' Tuesday, Wednesday and Thursday, then "
    "opened the hard part at 4:47pm on Friday, 13 minutes "
    "before it was due, and discovered 'nearly' had been "
    "doing a lot of unpaid overtime in that sentence all week."
)

MAX_CHARS = 280


def validate(text):
    """Check the gate locally: 1-280 chars, not blank, one line."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Judge criteria guards: keep the concrete week (easy 80%,
    # three standups, 4:47pm Friday, 13 minutes) and the
    # final-clause twist ('nearly' doing unpaid overtime).
    for marker in ("easy 80%", "standup", "'nearly there'",
                   "4:47pm on Friday", "13 minutes"):
        if marker not in text:
            raise ValueError(f"entry is missing week detail: {marker}")
    if not text.endswith("unpaid overtime in that sentence all week."):
        raise ValueError("entry must keep its final-clause twist")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
