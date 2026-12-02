#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe as plain text to /output/entry.txt.

The recipe is a fixed, deterministic string: exact sauce amounts, protein,
vegetables, egg and aromatics; step-by-step cooking with times and heat
levels; two variation ideas; and three tips for grains that stay separate,
smoky and never soggy. No network, no randomness, no input files.
"""

import os

RECIPE = (
    "SMOKY CHILLI-CRISP FRIED RICE (serves 2)\n"
    "SAUCE: 1 tbsp soy, 1 tbsp kecap manis, 1 tsp fish sauce, 1 tsp oyster sauce, "
    "1 tsp chilli crisp, 1 tsp sesame oil.\n"
    "RICE: 400g cold day-old jasmine rice.\n"
    "PROTEIN: 150g diced chicken thigh. EGG: 2 beaten. VEG: 80g peas, 80g charred corn. "
    "AROMATICS: 3 garlic cloves, 2 tsp ginger, 1 shallot, chopped.\n"
    "1. Wok HIGH 2 min till smoking; 1 tbsp oil, fry chicken 3 min till charred, set aside.\n"
    "2. 1 tbsp oil, aromatics 30 sec till fragrant.\n"
    "3. Egg in, scramble 30 sec, push aside.\n"
    "4. Rice in, press flat, still 2 min for smoky crust, toss 2 min.\n"
    "5. Sauce in, peas, corn, chicken back; toss 1 min on HIGH.\n"
    "6. Off heat: spring onion, lime, shallots.\n"
    "VARIATIONS: (1) Prawn-pineapple: 150g prawns, 80g pineapple. "
    "(2) Shiitake-miso: 150g shiitake, extra egg, 1 tsp miso.\n"
    "TIPS: (1) Day-old cold rice only — fresh rice steams soggy. "
    "(2) Don't crowd the wok; fry in batches so grains toast. "
    "(3) Keep wok smoking hot, leave rice still — stillness makes the char."
)


def main() -> None:
    text = RECIPE
    # The gate requires UTF-8 text of 1 to 1000 characters, not only whitespace.
    assert 1 <= len(text) <= 1000, f"recipe length {len(text)} out of range"
    assert text.strip(), "recipe must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
