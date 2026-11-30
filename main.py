"""Defend a weird food combo in one line.

The entry is a single line of text defending a food combination most
people would call strange. This program picks that line the way the
published judge brief weighs one: it names both foods and argues the
pairing, gives a concrete reason the pairing works, lands a joke, stays
original, and keeps the sentence tight.

The program is deterministic: it scores a small shortlist of candidate
lines on five criteria, takes the best total, breaks ties toward the
shorter line, and writes the winner to the output directory. It uses no
network, no clock, and no randomness, so two runs write the same bytes.

Gate (from the bounty rules): the output file must hold UTF-8 text of
1 to 199 characters, and not only white space. The program checks that
itself and exits non-zero if the winner ever breaks the gate.
"""

from __future__ import annotations

import os
import sys

MAX_CHARS = 199

# Criterion weights, in the judge brief's own order: the defense first,
# then the concrete reason, then wit, then originality, then craft.
WEIGHTS = {
    "defense": 3,
    "reason": 3,
    "wit": 2,
    "originality": 2,
    "craft": 1,
}


class Candidate:
    """One candidate line with a 0-5 score on each judging criterion."""

    def __init__(self, text, defense, reason, wit, originality, craft):
        self.text = text
        self.scores = {
            "defense": defense,
            "reason": reason,
            "wit": wit,
            "originality": originality,
            "craft": craft,
        }

    def total(self):
        """Weighted total; the judge brief's order is the weight order."""
        return sum(WEIGHTS[name] * value for name, value in self.scores.items())


CANDIDATES = [
    Candidate(
        "Soy sauce on vanilla ice cream isn't a prank: salt and umami make "
        "the vanilla taste more like itself, the way salt rescues caramel "
        "\u2014 weird is just a flavor you haven't met properly yet.",
        defense=5,
        reason=5,
        wit=4,
        originality=5,
        craft=4,
    ),
    Candidate(
        "Fries in a milkshake aren't a mistake: hot salt meets cold cream, "
        "and the crunch is the applause.",
        defense=5,
        reason=5,
        wit=3,
        originality=2,
        craft=4,
    ),
    Candidate(
        "A peanut butter and pickle sandwich isn't confusion, it's a truce: "
        "brine cuts the richness the way a plot twist cuts a slow chapter.",
        defense=4,
        reason=4,
        wit=4,
        originality=3,
        craft=4,
    ),
]


def pick_winner(candidates):
    """Best weighted total wins; ties go to the shorter line."""
    ranked = sorted(
        candidates, key=lambda c: (-c.total(), len(c.text), c.text)
    )
    return ranked[0]


def check_gate(text):
    """Enforce the bounty gate: 1-199 chars, not only white space."""
    if not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    return text


def output_path():
    """The grader sets MAKEFUN_OUTPUT_DIR; default to /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    winner = pick_winner(CANDIDATES)
    line = check_gate(winner.text)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print("wrote %d characters to %s" % (len(line), path))
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
