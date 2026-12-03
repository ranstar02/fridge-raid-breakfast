"""The Fridge-Raid Smash.

A 10-minute, high-protein student breakfast from a basic fridge:
crispy egg-oat cakes, smoky peas, cool garlic yogurt. One pan,
about $1.50, ~40g protein per serving.

Writes the recipe text to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output) for the make.fun harness.

Deterministic: the recipe is a fixed string, so every run writes
byte-identical output.
"""

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

RECIPE = """The Fridge-Raid Smash — crispy egg-oat cakes, smoky peas, cool garlic yogurt. 10 minutes, one pan, ~40g protein. Serves 1, about $1.50.

You need: 2 eggs · 40g rolled oats · 60g frozen peas · 30g grated cheddar · 100g Greek yogurt · 1 small garlic clove · 1 slice bread · 1 tsp smoked paprika · pinch of chilli flakes · salt and pepper · 1 tsp oil.

1. Tip the peas into a mug, cover with boiling kettle water, leave 2 minutes, then drain.
2. Beat the eggs in a bowl, then stir in the oats, peas, cheddar, paprika, chilli, salt and pepper. Rest 1 minute so the oats drink up the egg.
3. Heat the oil in a pan over medium-high. Spoon in 2 fat cakes and fry 2–3 minutes a side, until golden with crisp edges.
4. While they fry, toast the bread and stir the crushed garlic into the yogurt with a pinch of salt.
5. Stack the cakes on the toast, spoon the garlic yogurt over the top, and eat at once, while the edges are still crackling.
"""

os.makedirs(OUTPUT_DIR, exist_ok=True)
with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(RECIPE)
