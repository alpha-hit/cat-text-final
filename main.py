"""The funniest one-line text from your cat at 3 A.M. (final round polish).

Variants drafted fresh in this session:
1. "3:07 a.m. notice: the bathroom door is closed, my water is in there,
   and your lease on this bed expires at 3:08."
2. "3:03 a.m. you left exactly one kibble in my bowl like a joke. i am
   awake now, so tonight the joke sleeps on your pillow."
3. "3:11 a.m. the blue blanket moved six inches. i am sitting on your
   chest until the rent situation improves."

Chosen: variant 1. The cat texts like a petty landlord serving formal
notice: an exact 3:07 timestamp, one named household grievance (the
closed bathroom door with the water bowl behind it), and a final-clause
power move with a one-minute deadline. Variant 2 was rejected because
the near-empty bowl is the most common cat complaint in the field and
its pillow threat is a familiar gag. Variant 3 was rejected because
sitting on the chest is a stock image and the rent line lands softer
than a lease expiring sixty seconds later.
"""

import os

LINE = "3:07 a.m. notice: the bathroom door is closed, my water is in there, and your lease on this bed expires at 3:08."


def main() -> None:
    assert 0 < len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
