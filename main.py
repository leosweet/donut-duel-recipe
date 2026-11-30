#!/usr/bin/env python3
"""Donut Duel entry: write one complete 1 kg high-protein flour donut
recipe to entry.txt. Standard library only, deterministic output."""

import os

RECIPE = """1 kg High-Protein Flour Donuts

Ingredients: 1000 g high-protein flour, 10 g instant yeast, 110 g sugar, 16 g salt, 3 eggs (150 g), 450 ml warm milk (35 C), 90 g butter.

1. Mix flour, yeast, sugar, salt; add eggs and milk, stir until smooth. Rest 15 minutes to hydrate the flour.
2. Knead 10-12 minutes until smooth and elastic (windowpane test). Beat in butter; knead 3 minutes more.
3. First rise: cover, warm place, 60-90 minutes, until doubled.
4. Roll 1.5 cm thick, cut rings, rest 30-45 minutes until puffy.
5. Fry at 175 C, 60-90 seconds a side, until golden. Drain on a wire rack.

Toppings: (1) Vanilla glaze: 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip donuts. (2) Cinnamon sugar: 100 g sugar, 2 tsp cinnamon; toss donuts.

Tips: (1) Hold oil at 175 C with a thermometer - cool oil soaks in, hot burns. (2) Never over-proof: rings that collapse when poked rose too far. (3) Cool on a rack, not paper, so the crust stays crisp."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE + "\n")

if __name__ == "__main__":
    main()
