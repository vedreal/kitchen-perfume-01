"""Kitchen Perfumery entry: write one inspired-by perfume recipe.

Stdlib only. The recipe is an original blend built from the public notes
of La Vie Est Belle (see NOTES.md for the variant scoring); it is not the
proprietary formula. Amounts sum to exactly 30.0 g.
"""
import os

RECIPE = """Sweet Life, La Vie Est Belle-inspired: an original blend from its public notes, not the proprietary formula.
Need: 0.1g kitchen scale, beaker, 30ml spray bottle, fragrance oils labelled by note.
Top: pear 0.8g, blackcurrant 0.6g. Heart: iris 0.7g, jasmine 0.8g, orange blossom 0.7g.
Base: praline 1.0g, vanilla 0.8g, tonka bean 0.5g, patchouli 0.3g. Carrier: perfumer's alcohol 23.8g. Total 30.0g.
1. Weigh base oils into beaker, taring between each; swirl 10s. Add heart oils, swirl, then top oils.
2. Away from flames, pour in alcohol slowly, stir 30s, funnel into bottle, cap, shake 10s.
3. Macerate in a dark cupboard 14 days, shaking gently daily; rest 2 days, then spray.
Patch test first: dab a little inside your elbow, wait 24 hours; do not wear it if irritation appears.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
