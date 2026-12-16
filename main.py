"""Oversalted-soup rescue entry writer.

Mechanism: the finished entry text is kept as one immutable constant
below and written verbatim to the output file, so the published method
never drifts between runs. The dilution maths it documents is staged:
remove one-third of the salty broth and replace it with unsalted water
(a one-quarter swap on the repeat pass), then let acid and fat soften
whatever saltiness remains.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = 'Save the Soup in 15 Minutes\n1) Ladle out one-third of the broth into a jug; freeze it later as seasoned stock, so nothing is wasted.\n2) Replace it with the same amount of hot unsalted water, plus 2 finely diced carrots and 1 small diced potato.\n3) Simmer 8-10 minutes, until just tender. Still harsh? Repeat once, removing one-quarter.\n4) Stir in 1 tablespoon lemon juice and 2 tablespoons cream or olive oil. Taste; add a pinch of sugar only if still harsh.\n5) Serve with unsalted bread.\nWhy it works: replacing salty broth truly dilutes the salt, fresh vegetables restore body, and acid plus fat soften the remaining saltiness.'

def main():
    """Write ENTRY verbatim to OUTPUT_PATH, creating the directory first.

    The write is deliberately a plain UTF-8 text dump with no trailing
    newline added: the step order and the one-third / one-quarter
    dilution ratios must reach the reader exactly as authored, byte for
    byte, because swapping them would change the rescue itself.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
