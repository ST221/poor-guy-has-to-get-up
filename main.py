"""Late Again: one excuse for being late, about a wave meant for somebody else.

The line follows the mistake as it grows: a wave, whose wave it was, and how far
the speaker went to cover it up. Each step only works after the one before it.
"""

import os
import sys
from pathlib import Path

LIMIT = 160
STEPS = (
    "Sorry I'm late,",
    "I waved back at a man",
    "who wasn't waving at me,",
    "and I had to get on his bus",
    "to make it look right.",
)


def tell(steps):
    """The steps as one line, or an error naming what broke."""
    excuse = " ".join(steps)
    if not excuse.isprintable():
        raise ValueError("a line break, tab or control character slipped in")
    if len(excuse) > LIMIT:
        raise ValueError(f"{len(excuse) - LIMIT} characters over the limit of {LIMIT}")
    if not excuse.startswith("Sorry I'm late"):
        raise ValueError("it has to be plain from the start that this is an excuse")
    wave, mistake, bus = (excuse.find(w) for w in ("waved", "wasn't waving", "bus"))
    if not 0 <= wave < mistake < bus:
        raise ValueError("the wave, the mistake and the bus have to come in that order")
    if 2 * bus < len(excuse):
        raise ValueError("the bus is the surprise, keep it for the second half")
    return excuse


def main():
    try:
        excuse = tell(STEPS)
    except ValueError as problem:
        sys.exit(f"no excuse: {problem}")
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(excuse.encode("utf-8"))
    print(f"{len(excuse)}/{LIMIT}  {excuse}")


if __name__ == "__main__":
    main()
