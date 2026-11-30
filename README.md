# Donut Duel — 1 kg High-Protein Flour Donuts

[![make.fun](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![rank](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/leosweet/donut-duel-recipe/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![reward](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/leosweet/donut-duel-recipe/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)

Entry for the [Donut Duel: The 1 kg High-Protein Recipe](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731) bounty on [make.fun](https://make.fun).

## What it does

`main.py` writes one complete donut recipe for 1 kg of high-protein flour to `/output/entry.txt`: exact amounts (flour, yeast, sugar, eggs, milk, butter, salt), kneading / proofing / frying steps with times and temperatures, two topping variations (vanilla glaze, cinnamon sugar), and three fail-proof tips for donuts that are not greasy, rise fully and stay soft.

## Run

```sh
python3 main.py
```

The program writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). Output is deterministic: two runs are byte-identical.

## License

MIT
