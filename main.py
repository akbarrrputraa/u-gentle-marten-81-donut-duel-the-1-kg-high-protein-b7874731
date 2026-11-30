#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt. The entry is judged pairwise on how delicious it
sounds, how clear it is for a beginner, and how accurate its
measurements are, so the text is dense, exact, and complete:
ingredients with grams, timed kneading/proofing/frying steps with
temperatures, two toppings, and three fail-proof tips -- all inside
the 1000-character gate.
"""

import os

RECIPE = """GOLDEN PILLOW DONUTS -- 1 kg high-protein flour, 24 donuts

DOUGH: 1000 g high-protein flour, 11 g instant yeast, 120 g sugar, 15 g salt, 2 eggs (100 g), 480 ml warm milk (38C), 80 g soft butter, 1 tsp vanilla, 1/2 tsp nutmeg.

1. Mix flour, yeast, sugar, salt. Add eggs, milk, vanilla; knead 8 min. Work in butter; knead 7 min until smooth. Rest 10 min to relax the gluten.
2. Proof 60-75 min at 28C until doubled.
3. Roll 1.5 cm thick, cut 8 cm rings, rest 30 min until puffy.
4. Fry at 175C, 60-75 sec per side until deep golden. Drain on a rack, not paper.

TOPPINGS -- A) Vanilla glaze: 150 g icing sugar + 3 tbsp milk + 1/2 tsp vanilla. B) Cinnamon sugar: 100 g sugar + 2 tsp cinnamon; toss while warm.

TIPS -- 1) Keep oil at 175C: cooler soaks up grease, hotter burns the outside raw inside. 2) Don't over-proof: poke the dough, a slow spring-back means ready. 3) Fry 3-4 at a time so the oil stays hot.

Makes 24 -- ~215 kcal, 6.5 g protein each."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-1000")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
