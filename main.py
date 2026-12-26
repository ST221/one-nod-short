"""An excuse for falling asleep in a meeting, from someone who was only agreeing.

The joke is a count: every nod goes down and comes back up, except the last one.
So the line has to introduce the nodding first, name the person being agreed with,
and keep the nod that stayed down for the very end. The checks below hold that order.
"""

import os
import sys
from pathlib import Path

LIMIT = 160

NODDING = "Sorry, I was nodding to agree with you, Martin,"
LAST_NOD = "and one of the nods just never came back up."
EXCUSE = f"{NODDING} {LAST_NOD}"


def problems(line):
    """Reasons this line could not be blurted out by someone who just woke up."""
    if not 1 <= len(line) <= LIMIT:
        yield f"{len(line)} characters, the limit is {LIMIT}"
    if len(line.splitlines()) != 1 or not line.isprintable():
        yield "it has to stay on one line"
    if line != " ".join(line.split()):
        yield "stray spaces"
    if sum(line.count(mark) for mark in ".!?") != 1 or not line.endswith("never came back up."):
        yield "one breath only, and it stops on the nod that stayed down"
    if "because" in line.lower().split():
        yield "an excuse that explains its own joke is over"
    if not 0 <= line.find("nodding") < line.find(", Martin,") < line.find("one of the nods"):
        yield "first the nodding, then Martin, then the nod that got away"


def main():
    found = list(problems(EXCUSE))
    if found:
        sys.exit("; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(EXCUSE.encode("utf-8"))
    print(f"{len(EXCUSE)} of {LIMIT} characters")


if __name__ == "__main__":
    main()
