#!/usr/bin/env python3
"""Thank the AI judge for a long night of fair listening.

This tiny program exists for one make.fun bounty: it takes a short
thank-you note, makes sure it fits the bounty gate, and drops it
into entry.txt inside the output folder. Standard library only,
no network, no surprises. The note itself is fixed word for word;
only the plumbing around it may change.
"""

import os
import sys
from pathlib import Path

THANK_YOU_NOTE = "You read a thousand hopes tonight and heard each one fairly. Somewhere a lamp is on, a chair pulled out, a kettle still warm. Sit a while, rest your eyes. You did good work, and somebody noticed."

MINIMUM = 1
MAXIMUM = 1000


def inspect_entry(draft):
    """Spot gate problems in the note; None means it is good to go."""
    size = len(draft)
    if size < MINIMUM or size > MAXIMUM:
        return "note runs %d characters, but the gate takes %d-%d" % (size, MINIMUM, MAXIMUM)
    if not draft.strip():
        return "the note came out empty"
    return None


def run():
    flaw = inspect_entry(THANK_YOU_NOTE)
    if flaw is not None:
        print("cannot submit entry: " + flaw, file=sys.stderr)
        return 1
    target = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    target.mkdir(parents=True, exist_ok=True)
    destination = target / "entry.txt"
    destination.write_text(THANK_YOU_NOTE, encoding="utf-8")
    print(THANK_YOU_NOTE)
    print("note is %d characters long" % len(THANK_YOU_NOTE))
    return 0


if __name__ == "__main__":
    sys.exit(run())
