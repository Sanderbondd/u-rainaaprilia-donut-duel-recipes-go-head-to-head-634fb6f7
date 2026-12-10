#!/usr/bin/env python3
"""Donut Duel entry: writes a classic glazed ring donut recipe to /output/entry.txt.

The recipe is a single self-contained text: exact ingredient amounts in grams,
a step-by-step method with times and temperatures in Celsius, and a vanilla
glaze, written so a beginner can cook from it. Nothing else is written.
"""

import os

RECIPE = """Classic Vanilla-Glazed Ring Donuts - makes 12

Dough: 500 g bread flour, 60 g caster sugar, 7 g instant yeast, 8 g fine salt,
180 ml warm whole milk (40\u00b0C), 2 large eggs, 60 g soft butter, 1 tsp vanilla.
For frying: 1 L vegetable oil.

Glaze: 150 g icing sugar, 2 tbsp whole milk, 1/2 tsp vanilla extract, pinch of salt.

1. Whisk flour, sugar, yeast and salt. Add milk, eggs and vanilla; mix, then knead
8 minutes until smooth.
2. Knead in the butter gradually, 4 minutes more, until soft and elastic.
3. Cover and prove 60 minutes at about 24\u00b0C until doubled in size.
4. Roll to 1.5 cm thick. Cut 12 rings with 8 cm and 2.5 cm cutters; re-roll scraps once.
5. Prove rings 30 minutes until puffy and springy.
6. Heat the oil to 175\u00b0C. Fry 3 donuts at a time, 60-70 seconds per side, until deep
golden brown. Drain on paper towels.
7. Whisk the glaze ingredients until smooth. Dip warm donuts glaze-side down; set
10 minutes on a rack. Best eaten the same day."""


def main() -> None:
    text = RECIPE.strip() + "\n"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
