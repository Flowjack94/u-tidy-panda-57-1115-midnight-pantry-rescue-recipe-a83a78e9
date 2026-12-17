# SPDX-License-Identifier: MIT
"""Midnight Pantry Rescue Recipe Cards — make.fun entry.

Writes one recipe card to /output/entry.txt.
"""
import os

ENTRY = """SMOKY HARISSA SHAKSHUKA FOR ONE - 12 min
Tin, eggs, bread; 20cm lidded pan.
INGREDIENTS
1 tbsp olive oil; 1/2 onion (60g) and 2 garlic, sliced
1 tsp smoked paprika; 1/2 tsp cumin; 1-2 tsp harissa (or 1/4 tsp chilli)
200g tinned tomatoes; 100g chickpeas or white beans, drained
1/2 tsp sugar; 1/4 tsp fine salt; black pepper; 2 eggs
25g feta (optional); lemon if any; 1 thick bread slice
METHOD
1. Medium heat, onion in oil 4 min: sweet, golden edges.
2. Garlic, spices, harissa: 30 sec, brick-red, not brown.
3. Tomatoes, chickpeas, sugar, salt, pepper: simmer uncovered 5 min, mash a few chickpeas, thick and glossy.
4. Make 2 wells, eggs in, lid on, lowest heat 4-5 min; toast bread meanwhile. Whites set, yolks jammy; feta, lemon over.
Scoop onto toast.
PRO TIP: Sauce thicker than feels right before eggs: spoon trail holds 2 sec. Watery sauce overcooks eggs; if catching, add 1-2 tbsp water.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
