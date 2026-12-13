"""Write an original Baccarat Rouge 540-inspired home recipe.

The program is deterministic: it writes the same recipe text to
/output/entry.txt on every run, creating the output directory first.
Before writing, it checks the recipe against the entry gate (UTF-8
text, 1 to 1000 characters, not only white space) and checks that the
concentrate volumes in the recipe add up to the stated 1.8 ml, so a
typo in a proportion fails loudly instead of shipping a bad blend.
"""

import os

RECIPE = (
    "Ruby Air at Home (10 ml, 18%): from a perfumery supplier buy 10% "
    "dilutions, amberwood and ambergris accords, and perfumer's alcohol. "
    "In a glass vial blend base first: 0.70 ml ambroxan, 0.25 ml "
    "amberwood, 0.25 ml ambergris accord, 0.10 ml fir balsam, 0.10 ml "
    "cedarwood, 0.05 ml sugar-cane/caramel accord, 0.05 ml oakmoss; "
    "then heart/top: 0.20 ml jasmine absolute and 0.10 ml saffron oil. "
    "Rest the concentrate 48 hours, add 8.2 ml perfumer's alcohol, cap, "
    "shake 30 seconds. Macerate 14 days cool and dark, shaking daily "
    "the first week; the saffron sparkle settles into warm, sweet, "
    "mineral amber. Decant to a spray vial, patch-test, mist pulse "
    "points without rubbing, and store away from heat, light and flame. "
    "Ambroxan carries the spine, so saffron stays small and bright and "
    "fir balsam only dries the sugar; it is settled when a blotter "
    "spray smells of warm amber, not raw alcohol. Two sprays suffice."
)

# Concentrate volumes (ml) in the order they appear in RECIPE.
CONCENTRATE_ML = [0.70, 0.25, 0.25, 0.10, 0.10, 0.05, 0.05, 0.20, 0.10]
ALCOHOL_ML = 8.2
TOTAL_ML = 10.0


def check_recipe(text: str) -> None:
    """Raise ValueError if the text would fail the entry gate."""
    if not text.strip():
        raise ValueError("recipe is only white space")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"recipe is {len(text)} characters, gate is 1-1000")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def check_proportions() -> None:
    """Raise ValueError if the stated volumes do not add up."""
    concentrate = round(sum(CONCENTRATE_ML), 2)
    if concentrate != 1.8:
        raise ValueError(f"concentrate sums to {concentrate} ml, not 1.8")
    if round(concentrate + ALCOHOL_ML, 2) != TOTAL_ML:
        raise ValueError("concentrate plus alcohol is not 10.0 ml")
    strength = concentrate / TOTAL_ML * 100
    if strength != 18.0:
        raise ValueError(f"strength is {strength}%, not the stated 18%")


def main() -> None:
    check_recipe(RECIPE)
    check_proportions()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    # Read back and verify the bytes on disk match the recipe exactly.
    with open("/output/entry.txt", "rb") as handle:
        written = handle.read()
    if written != RECIPE.encode("utf-8"):
        raise ValueError("written entry.txt does not match the recipe")


if __name__ == "__main__":
    main()
