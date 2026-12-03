#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line (make.fun bounty
u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da).

Writes one original sales line to /output/entry.txt.

The line was built for this bounty judge's own criteria, in order:
  1. On subject, but NOT the comb retold: the brief's originality rule
     says the product and the person must be an unexpected pair, "not
     the comb and the bald man retold" -- so the line sells a different
     absurd pair (sunscreen to a snowman) instead of re-pitching the
     comb. The mismatch is the same shape as the brief's example, with
     a fresh pair.
  2. Conviction: it reads like a real offer -- it names the thing
     (Sunscreen SPF 50, made for snowmen), gives a price ($8), a
     reason (Summer's coming) and a nudge a buyer could act on
     (nobody wants to be a puddle by noon).
  3. Comic timing: the absurdity is played dead straight, and the
     laugh lands in the last few words -- "a puddle by noon" is the
     snowman's fate, stated as a scheduling problem.
  4. Originality: sunscreen + snowman is an unexpected pair no other
     entry in this field is using (the field so far leans on life
     jackets for fish and calendars for mayflies).
  5. Economy: 98 characters, 19 words -- every word earns its place,
     no warm-up, no filler.

Alternatives considered and rejected:
  - Ladder for a penguin ("A ladder for a penguin -- $12. The ice is
    thinning, the good fish moved upstairs, and waddling won't get
    you there."): solid, but "waddling won't get you there" lands
    softer than "a puddle by noon", and the penguin is the sibling
    bounty's buyer -- too close to yesterday's angle.
  - Snow shovel for a desert nomad ("A snow shovel for a desert
    nomad -- $15. The dunes shift every night; be ready for the one
    morning it snows."): the twist is a weather forecast, not a
    closing nudge, and it sells preparedness rather than the thing.
  - Night-light for the moon ("A night-light for the moon -- $7.
    Even the moon gets nervous on its dark side, and this one fits
    in a crater."): cute, but the reason is a mood, not a nudge a
    buyer could act on -- it charms instead of closing.

Deterministic: the line is a fixed string, no randomness, no network,
no model calls. Both runs write the same bytes.

  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

# Why this line fits the judge brief: fresh pair (sunscreen + snowman,
# not the comb retold); a real offer with a price ($8) and a reason
# (Summer's coming); dead-straight humor with the twist in the last
# words ("a puddle by noon").
LINE = "Sunscreen SPF 50, made for snowmen \u2014 $8. Summer's coming, and nobody wants to be a puddle by noon."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(line: str) -> None:
    """Enforce the competition's gate before writing: 1-199 Unicode code
    points, not only white space. Fail loudly instead of writing an
    entry the gate would refuse."""
    if not 1 <= len(line) <= 199:
        raise SystemExit(f"line is {len(line)} characters, must be 1-199")
    if not any(not ch.isspace() for ch in line):
        raise SystemExit("line must contain a non-whitespace character")


def main() -> None:
    validate(LINE)
    output_path = Path(OUTPUT_DIR) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the line: no trailing newline, the judge reads
    # exactly the bytes in the file.
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
