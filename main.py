# SPDX-License-Identifier: MIT
"""One bowl, five minutes: a spicy tuna roll, bowl-sized.

Second remake, deliberately unlike both earlier entries (cold
cottage cheese with chicken, then a warm cheeseburger bowl):
this one borrows the flavour people queue for at a sushi counter
and rebuilds it from supermarket staples. A tin of tuna mashed
with sriracha mayo and soy, piled over a steaming microwave rice
pouch with cucumber, avocado, sesame and torn nori. The rice
pouch heats in about ninety seconds while the tuna is mashed, so
five minutes is honest and nothing needs cooking from raw.

Protein math: 145g drained canned tuna is roughly 36-38g, a
250g microwave rice pouch about 6g and half an avocado about 2g
-- around 45g in total, so the 42g claim in the line is
conservative.
"""

import os
import sys

LIMIT = 180

RECIPE = (
    "42g protein, 5 min: mash 145g tuna with fiery sriracha "
    "mayo & soy, pile over steaming microwave rice with "
    "cucumber, avocado, sesame and torn nori. Spicy tuna roll, "
    "bowl-sized."
)


REQUIRED = ("42g protein", "5 min", "tuna", "microwave rice")


def validate(text: str) -> str:
    """Enforce the gate: one line, whole file within 180 chars.

    The gate counts the entire entry.txt file, trailing newline
    included, so the check is len(text) + 1, not len(text). The
    required phrases pin the two claims a judge scans for first
    (protein grams, five minutes) and the two ingredients that
    make the bowl plausible in that time (tinned tuna, microwave
    rice) so a careless edit cannot silently break the entry.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("exactly one plain-text line")
    if text != text.strip():
        raise ValueError("no leading or trailing whitespace")
    if not 0 < len(text) + 1 <= LIMIT:  # +1 trailing newline
        raise ValueError(f"file {len(text) + 1} chars over {LIMIT}")
    for word in REQUIRED:
        if word not in text:
            raise ValueError(f"recipe must name: {word}")
    return text


def main() -> int:
    text = validate(RECIPE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote recipe {len(text)}/{LIMIT} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
