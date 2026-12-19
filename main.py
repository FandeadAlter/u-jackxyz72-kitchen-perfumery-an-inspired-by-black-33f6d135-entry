"""Black Opium-inspired kitchen EDP: one recipe text, <=1000 characters.

Batch design: 30.0 g total at 15% fragrance (4.5 g scent materials +
25.5 g perfumer's alcohol), every amount a multiple of 0.1 g so an
ordinary kitchen scale can weigh it. Vanilla and black coffee lead,
jasmine and orange blossom form the white-flower heart, pear and pink
pepper sparkle on top, patchouli and cedar ground the base.
"""

import os

# --- Named sections -------------------------------------------------------

TITLE = "Black Opium-inspired kitchen EDP: 30.0g, 8 notes, 15%"

# (note group, material, grams) in mixing order: base, heart, top.
INGREDIENTS = [
    ("base", "vanilla absolute", 1.0),
    ("base", "patchouli oil", 0.5),
    ("base", "cedarwood oil", 0.5),
    ("heart", "black coffee absolute", 0.8),
    ("heart", "jasmine absolute", 0.6),
    ("heart", "orange blossom absolute", 0.5),
    ("top", "pear accord", 0.4),
    ("top", "pink pepper oil", 0.2),
]
ALCOHOL_G = 25.5  # perfumer's alcohol, 95% ethanol

BATCH = (
    "Weigh (0.1g scale) into a clean glass beaker, base, then heart, then top: "
    + ", ".join(f"{name} {grams:.1f}g" for _, name, grams in INGREDIENTS)
    + ". Scent total 4.5g."
)

STEPS = (
    "Swirl 1 minute (warm thick coffee/vanilla bottles in lukewarm water "
    "5 minutes if they will not pour). Cap, rest concentrate 48 hours. Add "
    "perfumer's alcohol (95% ethanol) 25.5g, shake 30 seconds, pour into a "
    "50ml glass spray bottle (about 37ml made)."
)

CURE = (
    "Macerate 14 days, cool and dark, shaking gently daily in week 1; "
    "rest 2 days before use. Label name/date."
)

SAFETY = (
    "Safety: ventilate, gloves on, away from flames/heat (flammable); "
    "avoid eyes/broken skin, never ingest, keep from children. Patch-test "
    "one spray inside the elbow, wait 24 hours; stop if red/itchy. If a "
    "supplier's max skin-use rate is lower, cut that oil, top up with alcohol."
)


def build_entry() -> str:
    text = "\n".join([TITLE, BATCH, STEPS, CURE, SAFETY])
    scent_g = round(sum(grams for _, _, grams in INGREDIENTS), 10)
    assert scent_g == 4.5, scent_g
    assert scent_g + ALCOHOL_G == 30.0
    assert round(100 * scent_g / 30.0) == 15
    assert 1 <= len(text) <= 1000, len(text)
    return text


def main() -> None:
    text = build_entry()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)
    print(f"\n[{len(text)} chars, 30.0g total -> {path}]")


if __name__ == "__main__":
    main()
