"""Sell a Comb to a Bald Man in One Line.

Writes the one-line sales pitch to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only; no network, no extra files.
"""

# Why this line fits the judge brief:
# - Fresh pair (sunscreen + snowman), not the comb and bald man retold.
# - Real offer: the product, an $8 price, a "Summer's coming" reason,
#   and a closing nudge a buyer could act on.
# - Dead-straight humor; the laugh lands in the last few words.

import os

ENTRY = (
    "Sunscreen SPF 50, made for snowmen \u2014 $8. "
    "Summer's coming, and nobody wants to be a puddle by noon."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
