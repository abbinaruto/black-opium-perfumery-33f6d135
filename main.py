"""Black Opium-inspired kitchen perfume, written as one small recipe.

The blend follows the public note pyramid rather than any formula:
a bright pear and pink-pepper opening, coffee with jasmine and
orange blossom in the middle, and a vanilla, patchouli and cedar
base. Fragrance oils total 4.5g in 25.5g ethanol, a 15% dilution
for one 30g bottle that a beginner can weigh on a 0.01g scale.
"""

import os

TEXT = (
    "Black Opium-inspired coffee-vanilla perfume, one 30g bottle "
    "(original, not the formula; 15% fragrance)\n"
    "Top: pear fragrance oil 0.45g, pink pepper oil 0.15g\n"
    "Heart: coffee absolute 0.90g, jasmine absolute 0.60g, "
    "orange blossom absolute 0.45g\n"
    "Base: oil-soluble vanilla 1.05g, patchouli oil 0.45g, "
    "cedarwood oil 0.45g\n"
    "Carrier: perfumer's ethanol 25.50g\n"
    "Weigh on a 0.01g scale into a dark glass bottle: base first, "
    "then heart, then top; swirl 1 minute, add ethanol, cap and "
    "shake gently. Label with date and ingredients. Macerate cool "
    "and dark 21 days, shaking daily for week 1 then weekly; rest "
    "48 hours before spraying. If cloudy, chill 2 hours and filter "
    "through an unbleached coffee filter.\n"
    "Safety: check each supplier's IFRA skin limit and never exceed "
    "the lowest. Patch-test one drop inside the elbow; wait 24-48 "
    "hours and skip if itchy, red or sore. Avoid eyes and broken "
    "skin; flammable, so keep from flame, heat and children."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
