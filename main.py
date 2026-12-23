"""Late Again: one excuse for being late, told in the order it happened.

Three beats: the alarm, the sympathy, the fact that ruins it. The joke only
works if the last beat really comes last and is the shortest, so that is
checked before anything is written.
"""

import os
import sys
from pathlib import Path

LIMIT = 160
BEATS = (
    'I heard an alarm at 6:30, thought "poor guy, he has to get up,"',
    "and went back to sleep.",
    "I live alone.",
)


def tell(beats):
    """The beats as one line, or an error naming what broke."""
    excuse = " ".join(beats)
    if not excuse.isprintable():
        raise ValueError("a line break, tab or control character slipped in")
    if len(excuse) > LIMIT:
        raise ValueError(f"{len(excuse) - LIMIT} characters over the limit of {LIMIT}")
    if min(beats, key=len) != beats[-1]:
        raise ValueError("the last beat has to be the shortest")
    if "alone" in " ".join(beats[:-1]):
        raise ValueError("the ending is given away early")
    return excuse


def main():
    try:
        excuse = tell(BEATS)
    except ValueError as problem:
        sys.exit(f"no excuse: {problem}")
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_bytes(excuse.encode("utf-8"))
    print(f"{len(excuse)}/{LIMIT}  {excuse}")


if __name__ == "__main__":
    main()
